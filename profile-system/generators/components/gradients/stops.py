from generators.core.svg.builder import node


def gradient(parent, kind, identifier, offsets, colors, **geometry):
    element = node(parent, kind, id=identifier, **geometry)
    for offset, color in zip(offsets, colors, strict=True):
        node(element, "stop", offset=offset, stop_color=color)
    return element
