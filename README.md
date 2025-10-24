## Prerequisites

- Python 3.12+
- `pip` (Python package manager)


## Setup Instructions

### 1. Create a Virtual Environment

```python3 -m venv vir_env```

### 2. Activate the Virtual Environment
#### On Linux/macOS
```source vir_env/bin/activate```

#### On Windows (PowerShell)
```.\vir_env\Scripts\Activate.ps1```

### 3. Install Dependencies
```pip install fastapi fastapi[standard]```

### 4. Create the Application File
Create a file named app.py and paste your FastAPI code into it.

### 5. Run the Development Server
```fastapi dev app.py```

### 6. Access the API
Open your browser and visit the interactive Swagger UI:
http://127.0.0.1:8000/docs
