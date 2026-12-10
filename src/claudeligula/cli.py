from __future__ import annotations

import json

import typer

from claudeligula.agent import Calypso

app = typer.Typer(no_args_is_help=True, add_completion=False)


@app.command()
def run() -> None:
    horse = Calypso()
    typer.echo(json.dumps(horse.tick(), indent=2))


@app.command()
def tweet(text: str) -> None:
    horse = Calypso()
    typer.echo(json.dumps(horse.tweet(text), indent=2))


@app.command()
def balances() -> None:
    horse = Calypso()
    typer.echo(json.dumps([b.model_dump() for b in horse.wallets.all()], indent=2))


@app.command()
def fetch(url: str) -> None:
    horse = Calypso()
    result = horse.browse(url)
    typer.echo(f"{result.status} {result.url} ({len(result.text)} chars)")


if __name__ == "__main__":
    app()
