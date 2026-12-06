from generators.core.svg.builder import node


def css_motion(config):
    rules = []
    for selector, (name, duration, easing, delay) in config["css"].items():
        rules.append(
            f".{selector} {{ animation: {name} {duration}s {easing} "
            f'{config["repeat"]["css"]} {delay}s; }}'
        )
    for name, tracks in config["keyframes"].items():
        for property_name, frames in tracks.items():
            declarations = " ".join(
                f"{at} {{ {property_name}: {value}; }}" for at, value in frames.items()
            )
            rules.append(f"@keyframes {name} {{ {declarations} }}")
    return "\n".join(rules)


def translate_gradient(parent, settings, repeat):
    node(
        parent, "animateTransform", attributeName="gradientTransform",
        type="translate", from_="0 0", to=f'{settings["distance"]} 0',
        dur=f'{settings["duration"]}s', repeatCount=repeat,
    )


def animate_values(parent, attribute, settings, repeat):
    node(
        parent, "animate", attributeName=attribute, dur=f'{settings["duration"]}s',
        values=";".join(map(str, settings["values"])),
        calcMode=settings["mode"], repeatCount=repeat,
    )
