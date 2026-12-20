import os
import pickle
import re
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from docutils import nodes
from docutils.nodes import Node, document, field_list
from sphinx import addnodes

manual_dir = (
    Path(os.path.dirname(os.path.realpath(__file__))) / ".."
).resolve()
doctree_to_parse = (
    manual_dir / "build/doctrees/chapters/appendix/mixxx_controls.doctree"
)
output = manual_dir / "build/mixxx-controls.d.ts"


# ======================================
# Read Mixxx controls from documentation
# ======================================


@dataclass
class Group:
    name: str
    description: list[str]
    version_added: str | None
    deprecated_since: str | None


@dataclass
class Control:
    name: str
    groups: list[str]
    description: list[str]
    val_range: list[str]
    version_added: str | None
    is_read_only: bool
    feedback: str | None
    deprecated_since: str | None
    is_pot_meter: bool

    @staticmethod
    def from_node(node: addnodes.desc) -> "Control":
        signatures: list[addnodes.desc_signature] = list(
            node.findall(addnodes.desc_signature)
        )

        content = next(node.findall(addnodes.desc_content))
        fl = next(content.findall(nodes.field_list), None)
        val_range, is_read_only = range_and_readonly(fl)

        return Control(
            signatures[0]["control"],
            list(sorted(map(lambda s: s["group"], signatures))),
            text_content(content),
            val_range,
            get_version_added(content),
            is_read_only,
            get_feedback(fl),
            get_deprecated(content),
            is_pot_meter(content),
        )


def read_doctree(doctree_path: Path):
    with open(doctree_path, "rb") as f:
        doc = pickle.load(f)
    return doc


def markdown_row(row: list[str], fillchar: str = " ") -> str:
    row_str = "|".join([row[i].ljust(3, fillchar) for i in range(len(row))])
    return "|" + row_str + "|"


def markdown_table(table: list[list[str]]) -> list[str]:
    lines = []
    header = table[0]

    lines.append(markdown_row(header))
    lines.append(markdown_row(["---" for _ in range(len(header))], "-"))
    lines.extend([markdown_row(row) for row in table[1:]])

    return lines


def text_content(node: nodes.Element) -> list[str]:
    lines: list[str] = []
    for c in node.children:
        if isinstance(c, nodes.table):
            table = read_table(c)
            lines.extend(markdown_table(table))
        elif isinstance(c, nodes.paragraph):
            lines.extend(c.astext().split("\n"))

    return lines


def filter_children(n: Node, tagname: str) -> "filter[Node]":
    return filter(
        lambda n: isinstance(n, nodes.Element) and n.tagname == tagname,
        n.children,
    )


def field_list_find(fl: field_list, name: str) -> nodes.field | None:
    for f in filter_children(fl, "field"):
        fn = next(filter_children(f, "field_name"), None)
        if fn is not None and fn.astext() == name:
            return f  # type: ignore
    return None


def field_content(field: nodes.field | None) -> nodes.field_body | None:
    if field is None:
        return None
    return next(filter_children(field, "field_body"), None)  # type: ignore


def field_text(fl: field_list | None, name: str) -> list[str]:
    if fl is None:
        return []
    field_body = field_content(field_list_find(fl, name))

    if field_body:
        return text_content(field_body)
    return []


def range_and_readonly(fl: nodes.field_list | None) -> tuple[list[str], bool]:
    if fl is None:
        return [], False

    # Ranges given as a table declare read-only in the field name
    table_range = field_text(fl, "Range (read-only)")
    if table_range:
        return table_range, True

    val_range = field_text(fl, "Range")
    is_read_only = False

    for i in range(len(val_range)):
        Line_cleaned, count = re.subn(", read-only", "", val_range[i])
        if count > 0:
            is_read_only = True
            val_range[i] = Line_cleaned

    return val_range, is_read_only


def get_feedback(fl: field_list | None) -> str | None:
    if fl is None:
        return None

    field = field_list_find(fl, "Feedback")
    if field is None:
        return None

    feedback = field_content(field)

    return "".join(text_content(feedback)) if feedback else None


def get_version_modified_tag(
    content: nodes.Element, attr: str, attr_val: str
) -> addnodes.versionmodified | None:
    tags = content.findall(addnodes.versionmodified)
    return next(filter(lambda t: t[attr] == attr_val, tags), None)


def get_deprecated(content: nodes.Element) -> str | None:
    dep_tag = get_version_modified_tag(content, "type", "deprecated")
    if dep_tag:
        return (
            dep_tag.astext().replace("Deprecated since", "").replace("\n", " ")
        ).strip()
    return None


def get_version_added(content: nodes.Element) -> str | None:
    dep_tag = get_version_modified_tag(content, "type", "versionadded")
    if dep_tag:
        return dep_tag.astext().replace("\n", " ").strip()
    return None


def read_table(node: nodes.table) -> list[list[str]]:
    table_data = []

    for row_elem in node.findall(nodes.row):
        row_content = []

        for entry_elem in row_elem.findall(nodes.entry):
            all_text_parts = entry_elem.astext()
            cell_text = " ".join("".join(all_text_parts).split())
            row_content.append(cell_text)

        if row_content:
            table_data.append(tuple(row_content))

    return table_data


@dataclass
class PotMeterSuffix:
    suffix: str
    description: str


def read_pot_meter_suffixes(doc: document) -> list[PotMeterSuffix]:
    cpms_table: nodes.table = next(
        doc.findall(
            lambda n: (
                isinstance(n, nodes.table) and "Control Suffix" in n.astext()
            )
        )
    )  # type: ignore
    return [
        PotMeterSuffix(cpms[0], cpms[1]) for cpms in read_table(cpms_table)[1:]
    ]


def is_pot_meter(content: addnodes.desc_content) -> bool:
    return (
        next(
            content.findall(
                lambda n: (
                    isinstance(n, addnodes.pending_xref)
                    and "controlpotmeter" in n["reftarget"]
                )
            ),
            None,
        )
        is not None
    )


def extract_group_info(desc: addnodes.desc) -> Group:
    content = next(desc.findall(addnodes.desc_content))
    name: str = next(desc.findall(addnodes.desc_signature))["ids"][0].replace(
        "controlgroup-", ""
    )
    return Group(
        name,
        text_content(content),
        get_version_added(content),
        get_deprecated(content),
    )


def read_group_info(doc: document) -> list[Group]:
    tags = filter(
        lambda n: "objtype" in n.attributes and n["objtype"] == "controlgroup",
        doc.findall(addnodes.desc),
    )
    return list(map(extract_group_info, tags))


# ====================================
# Generate TypeScript type definitions
# ====================================

type GroupedControls = dict[str, dict[str, Control]]


def ts_group_doc_comment(group: Group) -> list[str]:
    lines = (
        group.description
        if len(group.description) > 0
        else ["(No description)"]
    )
    if group.version_added:
        lines = [*lines, "", f"@since {group.version_added}"]
    if group.deprecated_since:
        lines = [*lines, f"@deprecated since {group.deprecated_since}"]
    return comment_lines(lines)


def ts_control_doc_comment(control: Control) -> list[str]:
    lines = []

    if len(control.description) > 0:
        lines.extend(control.description)
    else:
        lines.append("(No description)")
    lines.append("")
    lines.append(f"@groups {', '.join(control.groups)}")

    if len(control.val_range) > 0:
        if len(control.val_range) == 1:
            lines.append(f"@range {control.val_range[0]}")
        else:
            lines.append("@range")
            lines.extend(control.val_range)
    if control.feedback:
        lines.append(f"@feedback {control.feedback}")
    if control.version_added:
        lines.append(f"@since {control.version_added}")
    if control.is_read_only:
        lines.append("@readonly")
    if control.is_pot_meter:
        lines.append("@kind pot meter control")
    if control.deprecated_since:
        lines.append(f"@deprecated since {control.deprecated_since}")

    return comment_lines(lines)


def filter_controls(
    groupControls: GroupedControls, filter: Callable[[Control], bool]
) -> GroupedControls:
    filtered_controls = {}
    for group, c in groupControls.items():
        f_c = {k: v for k, v in c.items() if filter(v)}
        if len(f_c) > 0:
            filtered_controls[group] = f_c
    return filtered_controls


def tabs(count: int) -> str:
    return "".join(["   " for _ in range(count)])


def group_var(name: str) -> str:
    return re.sub(r"[^0-9A-Za-z]", "", name) + "Control"


def replace_dynamics(name: str) -> tuple[str, int]:
    # Placeholder letters used in the manual (e.g. [ChannelN], hotcue_X_set,
    # parameterK) at the end or before ] or _, except DJ. Other capitals are
    # part of the real name, e.g. VuMeterL.
    return re.subn(r"([IKMNX]|(?<!D)J)(?=\]|$|_)", r"${number}", name)


def control_var(name: str, is_pot_meter: bool) -> str:
    name, n = replace_dynamics(name)
    pm_str = "${PotMeterSuffix}" if is_pot_meter else ""
    return f"`{name}{pm_str}`" if n > 0 or is_pot_meter else f'"{name}"'


def create_group_types_str(groups: list[Group]) -> list[str]:
    lines: list[str] = ["type GroupName = "]
    for group in sorted(groups, key=lambda g: g.name.casefold()):
        lines.extend(ts_group_doc_comment(group))
        lines.append(f"| {control_var(group.name, False)}")
    lines.append(";")
    return lines


def create_control_types_str(
    groupControls: dict[str, dict[str, Control]], prefix=""
) -> list[str]:
    lines: list[str] = []
    ctls: list[Control] = sorted(
        [c for gc in groupControls.values() for c in gc.values()],
        key=lambda c: c.name.casefold(),
    )
    for group, controls in sorted(
        groupControls.items(), key=lambda item: item[0].casefold()
    ):
        lines.append(f"type {prefix}{group_var(group)} = ")

        # controls
        for name, control in sorted(
            controls.items(), key=lambda item: item[0].casefold()
        ):
            lines.extend(ts_control_doc_comment(control))
            lines.append(f"| {control_var(name, control.is_pot_meter)}")

        # parent groups
        lines.extend(
            [
                f"| {prefix}{group_var(p)}"
                for p in find_group_parents(group, ctls)
            ]
        )
        lines.append(";\n")
    lines.extend(create_combined_types(ctls, prefix))
    return lines


def find_group_parents(group: str, controls: list[Control]) -> list[str]:
    parents = {
        "".join(c.groups)
        for c in controls
        if len(c.groups) > 1 and group in c.groups
    }
    return sorted(parents, key=str.casefold)


def create_combined_types(controls: list[Control], prefix: str) -> list[str]:
    lines = []
    groups = sorted(
        {el for c in controls for el in c.groups}, key=str.casefold
    )
    for group in groups:
        # If group has it's own controls, it should already exist
        if any(len(c.groups) == 1 and group in c.groups for c in controls):
            continue

        parents = find_group_parents(group, controls)
        if len(parents) > 0:
            parents_str = " | ".join([prefix + group_var(p) for p in parents])
            lines.append(f"type {prefix}{group_var(group)} = {parents_str};\n")
    return lines


def comment_lines(lines: list[str]) -> list[str]:
    lines = [f" * {line}" for line in lines]
    return ["\n/**"] + lines + [" */"]


def create_pot_meter_suffixes(pm_suffixes: list[PotMeterSuffix]) -> list[str]:
    lines = ["type PotMeterSuffix = ", '| ""']
    for pms in sorted(pm_suffixes, key=lambda p: p.suffix.casefold()):
        lines.extend(comment_lines([pms.description]))
        lines.append(f'| "{pms.suffix}"')
    lines.append(";\n")
    return lines


def create_dyn_group_link(key: str, prefix: str, name: str) -> str:
    return f"[key: `{key}`]: {prefix}{group_var(name)};"


def create_group_control_linking(
    groups: list[Group], type_prefix: str = ""
) -> list[str]:
    lines = [f"type {type_prefix}Controls = {{"]
    sorted_groups = sorted(groups, key=lambda g: g.name.casefold())
    group_count = [replace_dynamics(group.name) for group in sorted_groups]
    prefix = "" if type_prefix == "" else f"{type_prefix}.{type_prefix}"

    # static groups
    lines.extend(
        [
            f'"{group}": {prefix}{group_var(group)};'
            for group, count in group_count
            if count == 0
        ]
    )

    # dynamic groups
    dynamics = [
        create_dyn_group_link(group_count[i][0], prefix, sorted_groups[i].name)
        for i in range(len(group_count))
        if group_count[i][1] > 0
    ]
    if dynamics:
        lines.append("} & {")
        lines.extend(dynamics)

    lines.append("};")
    return lines


def extract_groups(grouped_controls: GroupedControls) -> list[str]:
    return sorted(
        {
            group
            for controls in grouped_controls.values()
            for c in controls.values()
            for group in c.groups
        },
        key=str.casefold,
    )


def get_group(name: str, groups: list[Group]) -> Group:
    try:
        return next(filter(lambda g: g.name == name, groups))
    except StopIteration:
        raise Exception(
            f"""\033[91mFound no description for {name} group\033[0m
Add .. mixxx:controlgroup:: {name} to mixxx_controls.rst"""
        )


def export_ts_types(
    output: Path,
    group_info: list[Group],
    controls: list[Control],
    pm_suffixes: list[PotMeterSuffix],
):
    lines: list[str] = create_pot_meter_suffixes(pm_suffixes)

    grouped_controls = defaultdict(dict)
    for control in controls:
        grouped_controls["".join(control.groups)][control.name] = control
    grouped_controls: GroupedControls = dict(grouped_controls)

    # read/write controls
    rw_controls = filter_controls(
        grouped_controls,
        lambda c: not c.is_read_only,
    )
    rw_groups = [
        get_group(name, group_info) for name in extract_groups(rw_controls)
    ]
    lines.extend(create_control_types_str(rw_controls))

    # read-only controls
    lines.append("\tnamespace ReadOnly {\n")
    lines.append("\t\t// Read-only controls")
    ro_controls = filter_controls(
        grouped_controls,
        lambda c: c.is_read_only,
    )
    ro_groups = [
        get_group(name, group_info) for name in extract_groups(ro_controls)
    ]
    lines.extend(create_group_control_linking(ro_groups, "ReadOnly"))
    lines.extend(create_control_types_str(ro_controls, "ReadOnly"))
    lines.append("\n\t}\n")

    # Write file
    with open(output, "w") as f:
        f.write(
            f"""// Mixxx control types
// Generated file, don't change by hand, will be overwritten

declare namespace MixxxControls {{
{"\n".join(create_group_types_str(group_info))}

/*
* Public
*/

export type Group = Utils.IsStrict extends true
? GroupName : GroupName | (string & {{}});


// All controls
type Ctrl<TGroup> = Utils.MapGroup<TGroup, Controls>
| Utils.MapGroup<TGroup, ReadOnly.ReadOnlyControls>;

// Only read & write controls (subset of Ctrl)
type CtrlRW<TGroup> = Utils.MapGroup<TGroup, Controls>;

/*
* Group <-> control linking
*/

// Read/Write controls
{"\n".join(create_group_control_linking(rw_groups))}

/*
* Values
*/
\t{"\n\t".join(lines)}

export interface Config {{
strict?: false; // default = loose
}}

// Internal helper types
namespace Utils {{
type IsStrict = Config["strict"] extends true ? true : false;
type Default = IsStrict extends true ? never : string & {{}};
type MapGroup<TGroup, TMap> = 0 extends 1 & TGroup
? string // any check
: TGroup extends keyof TMap
? TMap[TGroup] // found in map
: Default; // fallback
  }}
}}
"""
        )


if __name__ == "__main__":
    print("--- Read controls doctree ---")
    doc = read_doctree(doctree_to_parse)
    pm_suffixes = read_pot_meter_suffixes(doc)

    groups: list[Group] = read_group_info(doc)
    controls: list[Control] = []

    for section in doc.findall(nodes.section):
        if (
            "removed-controls" in section["ids"]
            or "mixxx-controls" in section["ids"]
        ):
            continue

        for node in section.findall(addnodes.desc):
            if (
                "mixxx" not in node["classes"]
                or "control" not in node["classes"]
            ):
                continue

            control = Control.from_node(node)
            controls.append(control)

    print(f"--- Generating {output} ---")
    export_ts_types(output, groups, controls, pm_suffixes)
