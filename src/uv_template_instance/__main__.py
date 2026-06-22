"""Command-line interface."""

import click


@click.command()
@click.version_option()
def main() -> None:
    """Uv Template Instance."""


if __name__ == "__main__":
    main(prog_name="uv-template-instance")  # pragma: no cover
