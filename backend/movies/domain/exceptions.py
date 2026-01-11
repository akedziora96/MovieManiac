class MovieDomainException(Exception):
    pass


class MovieNotFoundError(MovieDomainException):
    def __init__(self, slug: str):
        self.slug = slug
        super().__init__(f"Movie with slug '{slug}' not found")


class ReviewValidationError(MovieDomainException):
    def __init__(self, message: str):
        super().__init__(message)
