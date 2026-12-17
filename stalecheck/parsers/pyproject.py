from pathlib import Path
import tomllib
import logging

from packaging.requirements import Requirement

from stalecheck.parsers.parser import Parser


logger = logging.getLogger(__name__)

class PyProjectParser(Parser):
    def __init__(self, file: Path):
        self.file: Path = file

    def get_packages(self) -> list[Requirement]:
        """
        Checking dependencies in pyproject.toml file.
        Assuming that pyproject.toml is using PEP 621 format or
        poetry tool-specific standard.
        """
        with open(self.file, "rb") as file_obj:
            data = tomllib.load(file_obj)

        reqs = []

        pep621_reqs = data.get("project", {}).get("dependencies", [])
        if pep621_reqs:
            logger.debug("PEP 621 requirements are listed in pyproject.toml")
            reqs += pep621_reqs
        else:
            logger.debug("No PEP 621 requirements are listed in pyproject.toml")

        poetry_reqs = data.get("tool", {}).get("poetry", {}).get("dependencies", {})
        if poetry_reqs:
            logger.debug("Poetry requirements are listed in pyproject.toml")

            for name, version in poetry_reqs.items():
                if name == "python":
                    continue

                # convert poetry dict format `pkg = version` to PEP 508 string `pkg==version`
                reqs.append(f"{name}=={version}" if isinstance(version, str) else name)
        else:
            logger.debug("No poetry requirements are listed in pyproject.toml")

        return [Requirement(req) for req in reqs]
