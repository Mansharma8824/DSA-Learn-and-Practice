from pathlib import Path

log_file = Path(__file__).resolve().parent / "app.log"

def most_frequesnt_error(file_path):
    error_count = {}
    with open(file_path, "r") as file :
        for line in file:
            if "ERROR" in line:
                error_message = line.strip()
                error_count[error_message] = (error_count.get(error_message,0)+1)
        if not error_count:
            return None,0
        
        most_common = max(error_count, key= error_count.get)
        
        return most_common, error_count[most_common]
            
            
print(most_frequesnt_error(log_file))