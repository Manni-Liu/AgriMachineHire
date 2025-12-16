# import os
# from dotenv import load_dotenv

# load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

# from eoms import app

# if __name__ == "__main__":
#     app.run(debug=True)


import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

from eoms import app

if __name__ == "__main__":
    app.run(debug=True)   