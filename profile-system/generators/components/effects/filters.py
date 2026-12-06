from generators.core.svg.builder import node


def glow(parent, identifier, deviation, region, layers=1):
    effect = node(parent, "filter", id=identifier, **region)
    node(effect, "feGaussianBlur", stdDeviation=deviation, result="halo")
    merge = node(effect, "feMerge")
    for _ in range(layers):
        node(merge, "feMergeNode", in_="halo")
    node(merge, "feMergeNode", in_="SourceGraphic")
    return effect
