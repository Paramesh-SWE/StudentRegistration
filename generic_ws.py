from utils import input_validation
from database import sheet
import questionary

class GenericWS:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)
        
    def get_record_data(self) -> List[str | int]:
        return list(self.__dict__.values())


def generic_db(generic_ws):
    worksheet = sheet.worksheet(generic_ws)
    ws_name = generic_ws[0:(len(generic_ws)-1)]
    generic_list = worksheet.get_all_values()[1:]
    options = [f"1. Add {ws_name}", f"2. Fetch {ws_name} Information"]
    inp = questionary.select("Please select any of the action:", options).ask()
    
    if inp == f"1. Add {ws_name}":
        add_record(worksheet, ws_name)
    elif inp == f"2. Fetch {ws_name} Information":
        if len(generic_list) > 0:
            print(get_record_info(worksheet))
        else:
            print(f"\nPlease add {worksheet} before to enquire.")

def add_record(worksheet, name) -> GenericWS: 
    headers = worksheet.row_values(1)
    params = {}
    
    for header in headers:
        inp = input(f"\nPlease add {header}: ")
        params[header] = inp
    
    record = GenericWS(**params)

    last_row = len(worksheet.get_all_values()) if len(worksheet.get_all_values()) > 1 else 1
    worksheet.insert_row(record.get_record_data(), index=last_row+1)
    
    print(f"{name} is added successfully.")
    
    return record

def get_record_info(worksheet) -> str:
    while True:
        try:
            search = input("\nPlease enter the search query: ")
        except ValueError:
            print("\nPlease enter a valid search query.\n")  
        else:
            cell = worksheet.find(str(search))
            if cell:
                cell_row = worksheet.row_values(cell.row)
                headers = worksheet.row_values(1)
                v = ""
                for item in range(len(headers)):
                    v += f"\n{headers[item]}: {cell_row[item]}"
                return v
            print(f"\nThe entered {search} is not present in the database.")

