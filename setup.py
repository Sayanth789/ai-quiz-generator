from setuptools import find_packages, setup 

setup(
    name="mcqgenerator",
    version="0.0.0.1",
    author="sayanth",
    author_email="sayanth@369gmail.com",
    install_packages=["openai", "langchain", "stearmlit", "python-dotenv", "PyPDF2"],
    packages=find_packages()
)