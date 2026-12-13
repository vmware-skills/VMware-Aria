"""Interactive confirmation for destructive CLI commands.

The CLI has no flag that skips a confirmation. A write that needs a human
answer asks for one, and refuses when standard input is not a terminal: an
EOF or a piped answer cannot be told apart from a deliberate "yes" by the
program, so the safe direction is to stop. Scripts that need to inspect a
request without writing use ``--dry-run`` where the command offers it.
"""

from __future__ import annotations

import sys

import typer
from rich.console import Console

console = Console()


def stdin_is_tty() -> bool:
    """Whether standard input is an interactive terminal.

    Anything that cannot answer the question — no stdin, a closed stream, an
    object without ``isatty`` — counts as non-interactive. Fail closed.
    """
    try:
        return bool(sys.stdin is not None and sys.stdin.isatty())
    except (AttributeError, ValueError, OSError):
        return False


def require_interactive(action: str) -> None:
    """Stop with exit 2 unless a human at a terminal can answer."""
    if stdin_is_tty():
        return
    console.print(
        f"[red]Error: {action} needs an interactive terminal to confirm before it writes. "
        "Standard input is not a TTY, so the answer cannot be verified and the CLI will not "
        "assume yes. Run it in an interactive terminal; where the command offers --dry-run, "
        "that prints the request without writing.[/red]"
    )
    raise typer.Exit(2)


def confirm_once(message: str, *, action: str) -> None:
    """Ask once; ``q``/``n``/EOF aborts."""
    require_interactive(action)
    typer.confirm(message, abort=True)


def confirm_destructive(resource_type: str, resource_id: str, verb: str = "delete") -> bool:
    """Two prompts before an irreversible operation.

    The family's rule is that a CLI command whose MCP tool is annotated
    ``destructiveHint=True`` asks twice. Same shape as NSX-Security's helper,
    deliberately: a reader who has seen one should recognise the other.
    """
    require_interactive(f"Permanent {verb} of {resource_type} '{resource_id}'")
    console.print(
        f"[bold red]WARNING:[/] This will permanently {verb} {resource_type} "
        f"'[bold]{resource_id}[/]'. This cannot be undone."
    )
    if not typer.confirm("Are you sure you want to proceed?", default=False):
        return False
    return typer.confirm(
        f"Second confirmation: {verb.upper()} {resource_type} '{resource_id}'?", default=False
    )
