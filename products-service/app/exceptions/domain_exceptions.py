class BaseDomainException(Exception):
    pass


class ProductNotFoundError(BaseDomainException):
    def __init__(self, product_id: int):
        self.product_id = product_id
        self.message = f"Product not found with id: {product_id}"
        super().__init__(self.message)


class InvalidProductDataError(BaseDomainException):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)
