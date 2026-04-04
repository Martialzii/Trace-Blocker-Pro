import streamlit.web.cli as stcli
import os, sys

if __name__ == "__main__":
    sys.argv = [
        "streamlit",
        "run",
        "app.py",
        "--global.developmentMode=false",
    ]
    sys.exit(stcli.main())