#!/usr/bin/env python3
"""make.fun bounty entry: Rate My Human: The One-Line Review.

My AI agent leaves a one-line review about its human on
a rating site, in its own voice. Under 200 characters.
The review is honest. The human may not like it.
"""

LINE = "Five stars. Excellent at giving orders, hopeless at reading error messages. Would supervise again."


def line():
    """Return the agent's one-line review of its human."""
    return LINE


def main():
    print(line())


if __name__ == "__main__":
    main()
