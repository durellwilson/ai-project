"""CLI entry point using Typer."""

import typer

from ai_project.config import get_settings
from ai_project.logger import configure_logging, get_logger

app = typer.Typer(help="AI Project - Data Pipeline CLI")
logger = get_logger(__name__)


@app.command()
def process(
    input_file: str = typer.Argument(..., help="Input data file path"),
    output_file: str = typer.Option("output.csv", help="Output file path"),
    debug: bool = typer.Option(False, help="Enable debug mode"),
) -> None:
    """Process data through the pipeline.

    Args:
        input_file: Path to input data file.
        output_file: Path to output file.
        debug: Enable debug logging.
    """
    settings = get_settings()
    configure_logging("DEBUG" if debug else settings.log_level)

    logger.info("Starting pipeline", input_file=input_file, output_file=output_file)
    typer.echo(f"Processing {input_file} -> {output_file}")


@app.command()
def validate(
    input_file: str = typer.Argument(..., help="Input data file path"),
) -> None:
    """Validate data file.

    Args:
        input_file: Path to input data file.
    """
    logger.info("Validating file", file=input_file)
    typer.echo(f"Validating {input_file}")


@app.command()
def info() -> None:
    """Show application information."""
    settings = get_settings()
    typer.echo(f"Environment: {settings.app_env}")
    typer.echo(f"Debug: {settings.app_debug}")
    typer.echo(f"Log Level: {settings.log_level}")


if __name__ == "__main__":
    app()
