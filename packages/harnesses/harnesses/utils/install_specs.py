def split_versioned_agent_spec(spec: str) -> tuple[str, str | None]:
    """Split an agent install spec written as name[@version].

    Scoped npm packages such as ``@scope/name`` use a leading ``@`` that is not
    a version separator, so the version delimiter is the final non-leading one.
    """
    value = spec.strip()
    if not value:
        raise ValueError("Agent install spec cannot be empty.")

    separator = value.rfind("@")
    if separator <= 0:
        return value, None

    name = value[:separator]
    version = value[separator + 1 :]
    if not version:
        raise ValueError(
            f"Invalid agent install spec {spec!r}. Expected name[@version]."
        )
    return name, version
