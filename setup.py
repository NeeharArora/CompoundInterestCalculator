from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="compound-interest-calculator",
    version="1.0.0",
    author="Neehar Arora",
    author_email="your-email@example.com",
    description="A comprehensive compound interest calculator with scenario comparison",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/NeeharArora/CompoundInterestCalculator",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)
