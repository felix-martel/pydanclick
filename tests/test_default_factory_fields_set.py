"""Regression for fields with default_factory not appearing in model_fields_set."""

import click
from click.testing import CliRunner
from pydantic import BaseModel, Field

from pydanclick import from_pydantic


class FactoryModel(BaseModel):
    meta: dict = Field(default_factory=dict)
    name: str = "demo"


@click.command()
@from_pydantic(FactoryModel)
def cmd(factory_model: FactoryModel):
    click.echo(",".join(sorted(factory_model.model_fields_set)))
    click.echo(repr(factory_model.meta))


def test_default_factory_field_not_in_model_fields_set_when_unset():
    result = CliRunner().invoke(cmd, [])
    assert result.exit_code == 0, result.output
    first_line = result.output.splitlines()[0]
    fields_set = set(first_line.split(",")) if first_line else set()
    assert "meta" not in fields_set
    assert result.output.splitlines()[1] == "{}"


def test_default_factory_field_in_model_fields_set_when_set():
    result = CliRunner().invoke(cmd, ["--meta", '{"a": 1}'])
    assert result.exit_code == 0, result.output
    fields_set = set(result.output.splitlines()[0].split(","))
    assert "meta" in fields_set
    assert result.output.splitlines()[1] == "{'a': 1}"
