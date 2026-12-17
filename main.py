#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line - entry program.

Writes one sentence (18 words) explaining the modern job of a social
media manager to a grandma, in plain words, with the laugh built in.
The job is named by what the person does all day (posting food pictures
online for a living); the joke is that strangers pay to be made hungry.
No input is read, no network is used, the output is fully deterministic.
"""
import os

LINE = (
    "I post pictures of sandwiches online for a living, Grandma, "
    "and strangers pay me to make them hungry."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
