class BrowserClient:
    """Base simple para futuros clientes Selenium."""

    def open(self) -> None:
        raise NotImplementedError("Implementa aqui la apertura del navegador.")

    def close(self) -> None:
        raise NotImplementedError("Implementa aqui el cierre del navegador.")
