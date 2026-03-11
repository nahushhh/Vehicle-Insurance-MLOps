from setuptools import setup, find_packages
from dotenv import load_dotenv
import os

load_dotenv()

NAME = os.getenv("NAME")
EMAIL = os.getenv("EMAIL")
setup(
    name="src",
    version="0.0.1",
    author=NAME,
    author_email=EMAIL,
    packages=find_packages()
)