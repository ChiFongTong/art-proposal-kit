from __future__ import annotations

from pathlib import Path

import typer

from . import __version__
from .check import format_report, inspect_workspace, to_json
from .command_registry import command_registry
from .manifest import ADAPTERS
from .scaffold import InitError, init_workspace

app = typer.Typer(add_completion=False, help="Art Proposal Kit CLI.")


@app.command()
def init(
    adapter: str = typer.Option("codex", "--adapter", help="Agent adapter: codex or claude-code."),
    force: bool = typer.Option(False, "--force", help="Reinstall .art-proposal without overwriting proposal files."),
) -> None:
    """Initialize the current folder as a root-level proposal workspace."""
    if adapter not in ADAPTERS:
        raise typer.BadParameter(f"adapter must be one of: {', '.join(sorted(ADAPTERS))}")
    try:
        result = init_workspace(Path.cwd(), adapter=adapter, force=force)
    except InitError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(1) from exc

    typer.echo("Art Proposal Kit initialized.")
    typer.echo(f"Workspace: {result['workspace']}")
    if result["created"]:
        typer.echo("Created:")
        for item in result["created"]:
            typer.echo(f"  - {item}")
    if result["skipped"]:
        typer.echo("Kept existing proposal files:")
        for item in result["skipped"]:
            typer.echo(f"  - {item}")
    typer.echo("")
    typer.echo("Next prompt:")
    typer.echo(result["next_prompt"])


@app.command()
def check(
    json_output: bool = typer.Option(False, "--json", help="Print machine-readable JSON."),
) -> None:
    """Check harness integrity and proposal workflow state."""
    report = inspect_workspace(Path.cwd())
    typer.echo(to_json(report) if json_output else format_report(report))
    if not report["ok"]:
        raise typer.Exit(1)


@app.command("commands")
def commands_command(
    json_output: bool = typer.Option(False, "--json", help="Print machine-readable JSON."),
) -> None:
    """List Art Proposal Kit command documents."""
    commands = command_registry()
    if json_output:
        import json

        typer.echo(json.dumps({"commands": commands}, ensure_ascii=False, indent=2))
        return

    typer.echo("Art Proposal Kit commands")
    for command in commands:
        typer.echo(f"- {command['name']}: {command['summary']}")
        typer.echo(f"  file: {command['file']}")
        if command["next"]:
            typer.echo(f"  next: {command['next']}")


@app.command()
def version() -> None:
    """Print the Art Proposal Kit version."""
    typer.echo(__version__)


if __name__ == "__main__":
    app()
