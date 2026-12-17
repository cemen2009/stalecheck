from pathlib import Path

import click

from stalecheck.checker import Checker
from stalecheck.logger import setup_logger
from stalecheck.output import export_json, print_table
from stalecheck.settings import settings


@click.command()
@click.option("--file", "-f", type=click.Path(exists=True), help="Path to the dependency file")
@click.option("--export", type=click.Path(), help="Export results to a JSON file")
@click.option("--verbose", "-v", is_flag=True, default=settings.DEBUG, help="Enable verbose logging")
def stalecheck(file, export, verbose):
    setup_logger(verbose=verbose)

    results = Checker().run(Path(file) if file else None)

    if export:
        export_json(results, Path(export))
    else:
        print_table(results)
