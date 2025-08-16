from setuptools import setup

setup(
    name="analizador_texto",
    version="0.1",
    py_modules=["analizador_texto"],
    install_requires=["pytest"],
    entry_points={
        "console_scripts": ["analizador=analizador_texto:main"]
    }
)