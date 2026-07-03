from verisketch.parser.builders.base_builder import BaseBuilder


class AlwaysBuilder(BaseBuilder):
    def visit(self, node) -> None:
        pass