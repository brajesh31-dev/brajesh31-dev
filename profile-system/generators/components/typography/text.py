from generators.core.svg.builder import node


def centered_text(parent, content, metrics, **attributes):
    typography = {"font_weight": metrics["weight"]} if "weight" in metrics else {}
    if "opacity" in metrics:
        typography["opacity"] = metrics["opacity"]
    return node(
        parent, "text", content, x=metrics["x"], y=metrics["y"], text_anchor="middle",
        font_size=metrics["size"], letter_spacing=metrics["spacing"], **typography, **attributes,
    )
