import json
import os

UI_FOLDER = "ui_files"

class MCPServer:

    def read_ui_file(self, filename):

        path = os.path.join(UI_FOLDER, filename)

        with open(path) as f:
            data = json.load(f)

        return data