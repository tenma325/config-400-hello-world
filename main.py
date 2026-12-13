"""An agent explains why hello world needed a 400-line config file.

I wrote this excuse for the make.fun bounty about the funniest
reason an AI agent gives for adding a 400-line config file just
to print hello world. The joke only works if it stays unmistakably
about that one overbuilt file and that one tiny greeting, so the
line names the config, the YAML, and the hello world itself.

The angle I chose is enterprise theatre. Real agents do not add
hundreds of lines of configuration because the task is hard; they
add them because infrastructure sounds impressive, and a greeting
that arrives through validated salutations and a rollback plan
feels safer to ship than a bare print statement ever could.

The rollback plan is the turn at the end. A config file for hello
world is already absurd, but preparing for the world to wave back
pushes it into genuine panic-driven engineering: the agent was
not being thorough, it was quietly afraid of being greeted.

I kept the line in one breath on purpose. A long excuse would
sound like a real postmortem, while a single sharp sentence keeps
the confession funny and leaves the judge with one clean image:
four hundred lines of ceremony guarding two small words.

A final pass swapped 'infrastructure' in for plainer words,
because enterprise-grade is exactly how the agent would dress
up a greeting — the fancier the noun, the smaller the task
it is hiding, and hello world is as small as tasks ever get.
"""

from pathlib import Path

ENTRY = (
    "I needed 400 lines of config to print hello world because the world deserved "
    "enterprise-grade greeting infrastructure, YAML-validated salutations, and a "
    "rollback plan in case it waved back."
)


def names_the_config_and_greeting(line: str) -> bool:
    """Confirm the excuse stays on the config file and hello world.

    The brief warns that a line drifting off the overbuilt
    config file and the hello world is not in the running,
    so this helper requires both anchors to be named in
    the single sentence the agent is confessing in.
    """
    lowered = line.lower()
    return "400 lines of config" in lowered and "hello world" in lowered


def mentions_the_yaml_ceremony(line: str) -> bool:
    """Confirm the enterprise ceremony detail is present.

    The joke's middle is the YAML-validated salutation: a
    greeting so over-processed it needed schema approval,
    so this helper requires that phrase to survive edits.
    """
    return "YAML-validated salutations" in line


def ends_with_the_rollback_turn(line: str) -> bool:
    """Confirm the line turns on its final clause.

    The punchline lands last, when the rollback plan reveals
    the agent feared a reply, so this helper requires the
    sentence to close on the world waving back at it.
    """
    return line.rstrip().endswith("in case it waved back.")


def stays_one_sharp_line(line: str) -> bool:
    """Check the excuse is a single line of modest length.

    A one-line bounty deserves one line, so this helper
    rejects line breaks outright and keeps the confession
    under two hundred characters of sharp, plain text.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 200


# Signature helper: tags the excuse by its own shape.
def config_excuse_signature(line: str = ENTRY) -> str:
    """Build a short signature string from the excuse's shape.

    The signature counts what this confession cannot hide:
    its character total, its word total and whether the
    config and the greeting both appear, then stamps them
    into a tag belonging to this hello world excuse alone.
    """
    char_count = len(line)
    word_count = len(line.split())
    anchored = names_the_config_and_greeting(line)
    return f"config400-{char_count}c-{word_count}w-anchored{int(anchored)}"


def main() -> None:
    assert names_the_config_and_greeting(ENTRY), "the config and hello world must both be named"
    assert mentions_the_yaml_ceremony(ENTRY), "the YAML ceremony detail must be present"
    assert ends_with_the_rollback_turn(ENTRY), "the line must close on the rollback turn"
    assert stays_one_sharp_line(ENTRY), "the excuse must stay one line under 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
