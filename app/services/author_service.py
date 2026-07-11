from os import name

from urllib3.contrib.emscripten import request

from app.repositories.author_repository import AuthorRepository
from app.schemas.author import AuthorCreate,AuthorResponse
from app.models.author import Author

class AuthorService:
    def __init__(self,repository:AuthorRepository):
        self.repository = repository
    def get_all_authors(self) -> list[Author]:
        return self.repository.get_all_authors()
    def create_author(self, request : AuthorCreate) -> Author:
        return self.repository.create_author(request)