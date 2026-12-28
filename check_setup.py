"""Check that all required libraries are installed."""

import importlib
import sys

# Import name -> install name
LIBRARIES = {
    "pandas": "pandas",
    "numpy": "numpy",
    "sklearn": "scikit-learn",
    "pypdf": "pypdf",
    "streamlit": "streamlit",
}


def main() -> None:
    """Print the Python version and the status of each library."""
    print(f"Python version: {sys.version.split()[0]}")
    missing = []

    for import_name, install_name in LIBRARIES.items():
        try:
            module = importlib.import_module(import_name)
            print(f"[OK] {install_name} {module.__version__}")
        except ImportError as error:
            print(f"[MISSING] {install_name}: {error}")
            missing.append(install_name)

    if missing:
        print("\nSetup failed. Run: python -m pip install -r requirements.txt")
        sys.exit(1)

    print("\nAll libraries are installed. Setup successful!")


if __name__ == "__main__":
    main()
