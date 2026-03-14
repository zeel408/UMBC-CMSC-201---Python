"""
file:network.py
author:zeel Patel 
date: 10/4/23
section:44
email:zeelp1@umbc.edu
description : import json
import csv
"""

HYPHEN = "-"
QUIT = 'quit'
SWITCH_CONNECT = 'switch-connect'
SWITCH_ADD = 'switch-add'
PHONE_ADD = 'phone-add'
NETWORK_SAVE = 'network-save'
NETWORK_LOAD = 'network-load'
START_CALL = 'start-call'
END_CALL = 'end-call'
DISPLAY = 'display'


def connect_switchboards(switchboards, area_1, area_2):
    if area_1 not in switchboards or area_2 not in switchboards:
        print("Error: One or more switchboards do not exist.")
        return

    # Check if the switchboards are already connected
    if area_2 in switchboards[area_1]['trunk_lines']:
        print(f"Switchboards {area_1} and {area_2} are already connected.")
        return

    # Connect switchboards in both directions
    switchboards[area_1]['trunk_lines'].add(area_2)
    switchboards[area_2]['trunk_lines'].add(area_1)

    print(f"Switchboards {area_1} and {area_2} are now connected.")


def add_switchboards(Switchboards, area_code):
    # Check if switchboards is None or not properly initialized
    if Switchboards is None:
        add_switchboards = {}  # Initialize switchboards as an empty dictionary
       
    return switchboards 
    
    if area_code in Switchboards:
        print(f"Switchboard with area code {area_code} already exists.")
    else:
        switchboards[area_code] = {'trunk_lines': set(), 'local_phones': set()}
        print(f"Switchboard with area code {area_code} added.")

    


def add_phone(switchboards, area_code, phone_number):
    if switchboards is None:
        switchboards = {}

    parts = phone_number.split('-')

    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        print("Invalid phone number format. Please use the format: area_code-num_part_1-num_part_2")
        return switchboards

    area_code, num_part_1, num_part_2 = map(int, parts)

    # Check if area_code is in switchboards or not
    if area_code not in switchboards:
        switchboards[area_code] = {'trunk_lines': set(), 'local_phones': set()}
        print(f"Switchboard with area code {area_code} added.")

    switchboard = switchboards[area_code]
    local_phone = f"{area_code}-{num_part_1}-{num_part_2}"

    if local_phone in switchboard['local_phones']:
        print(f"Error: Phone {local_phone} already exists in the switchboard.")
        return switchboards

    switchboard['local_phones'].add(local_phone)
    print(f"Phone {local_phone} added to switchboard {area_code}.")
    return switchboards

def connect_phone(phone_num1, phone_num2, other_num=None): # helper function to connect the phones
    if other_num is None:
        other_num = set()

    # Check if the phones are already connected
    if phone_num2 in phone_connections.get(phone_num1, set()):
        return True

    # Mark the current phone as visited
    other_num.add(phone_num1)

    # Iterate through trunk lines connected to the current phone's switchboard
    for connected_area_code in switchboards.get(int(phone_num1.split('-')[0]), {}).get('trunk_lines', set()):
        connected_phone = f"{connected_area_code}-{phone_num1.split('-')[1]}-{phone_num1.split('-')[2]}"
        
        # Check if the connected phone has not been visited
        if connected_phone not in other_num:
            # Recursively check if there is a connection to the second phone
            if connect_phones(connected_phone, phone_num2, other_num):
                # Connect the phones
                phone_connections.setdefault(phone_num1, set()).add(phone_num2)
                phone_connections.setdefault(phone_num2, set()).add(phone_num1)
                return True

    return False


import json
def save_network(switchboards, file_name):
    network_data = {'switchboards': switchboards, 'phone_connections': phone_connections}

    with open(file_name, 'w') as file:
        if json.dump(network_data, file):
            print(f"Network saved to {file_name}.")
        else:
            print(f"Error saving network to {file_name}.")

    



def load_network(file_name):
    """
    :param file_name: the name of the file to load.
    :return: you must return the new switchboard network.  If you don't, then it won't load properly.
    """
    switchboard_network = {}

    if not os.path.exists(file_name):
        print(f"Error: File {file_name} does not exist.")
        return {}

    with open(file_name, 'r', newline='') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            area_code = int(row[0])
            trunk_lines = set(map(int, row[1:]))
            switchboard_network[area_code] = {'trunk_lines': trunk_lines, 'local_phones': set()}

    print(f"Switchboard network loaded from {file_name}.")
    return switchboard_network


def start_call(switchboards, start_area, start_number, end_area, end_number):
    start_phone = f"{start_area}-{start_number}"
    end_phone = f"{end_area}-{end_number}"

    # Check if both phone numbers exist in the network
    if start_phone not in phone_connections or end_phone not in phone_connections:
        print("Error: One or both phone numbers do not exist.")
        return

    # Check if the phones are already in a call
    if end_phone in phone_connections[start_phone]:
        print(f"{start_phone} and {end_phone} are already connected.")
        return

    # Check if there is a valid path between the phones using switchboards
    if not connect_phones(start_phone, end_phone):
        print(f"{start_phone} and {end_phone} were not connected.")
        return

    print(f"{start_phone} and {end_phone} are now connected.")

    


def end_call(switchboards, start_area, start_number):
    start_phone = f"{start_area}-{start_number}"

    # Check if the phone number exists in the network
    if start_phone not in phone_connections:
        print(f"Error: Phone number {start_phone} does not exist.")
        return

    # Check if the phone is in a call
    if not phone_connections[start_phone]:
        print(f"{start_phone} is not in a call.")
        return

    # Disconnect the phone from any ongoing calls
    for connected_phone in phone_connections[start_phone]:
        phone_connections[connected_phone].remove(start_phone)

    # Clear the ongoing calls for the specified phone
    phone_connections[start_phone] = set()

    print(f"Call ended for {start_phone}.")


def display(switchboards):
    if switchboards is None:
        print("Error: switchboards is not properly initialized.")
        return

    if connected_phones is None:
        connected_phones = set()

    print("Switchboards:")
    for area, data in switchboards():
        print('Switchboard with area code:', area)
        print('Trunk lines are:', ', '.join(map(str, data['trunk_lines'])))
        
        if data['local_phones']:
            print("Local phone numbers are:")
            for local_phone in data['local_phones']:
                status = 'connected' if local_phone in connected_phones else 'not in use'
                print(f"Phone with number: {local_phone} is {status}.")
        else:
            print("    Local phone numbers are: No local phones in use.")

if __name__ == '__main__':
    switchboards = None  # probably {} or []
    s = input('Enter command: ')
    while s.strip().lower() != QUIT:
        split_command = s.split()
        if len(split_command) == 3 and split_command[0].lower() == SWITCH_CONNECT:
            area_1 = int(split_command[1])
            area_2 = int(split_command[2])
            connect_switchboards(switchboards, area_1, area_2)
        elif len(split_command) == 2 and split_command[0].lower() == SWITCH_ADD:
            add_switchboards(switchboards, int(split_command[1]))
        elif len(split_command) == 2 and split_command[0].lower() == PHONE_ADD:
            number_parts = split_command[1].split('-')
            area_code = int(number_parts[0])
            phone_number = int(''.join(number_parts[1:]))
            add_phone(switchboards, area_code, phone_number)
        elif len(split_command) == 2 and split_command[0].lower() == NETWORK_SAVE:
            save_network(switchboards, split_command[1])
            print('Network saved to {}.'.format(split_command[1]))
        elif len(split_command) == 2 and split_command[0].lower() == NETWORK_LOAD:
            switchboards = load_network(split_command[1])
            print('Network loaded from {}.'.format(split_command[1]))
        elif len(split_command) == 3 and split_command[0].lower() == START_CALL:
            src_number_parts = split_command[1].split(HYPHEN)
            src_area_code = int(src_number_parts[0])
            src_number = int(''.join(src_number_parts[1:]))

            dest_number_parts = split_command[2].split(HYPHEN)
            dest_area_code = int(dest_number_parts[0])
            dest_number = int(''.join(dest_number_parts[1:]))
            start_call(switchboards, src_area_code, src_number, dest_area_code, dest_number)

        elif len(split_command) == 2 and split_command[0].lower() == END_CALL:
            number_parts = split_command[1].split(HYPHEN)
            area_code = int(number_parts[0])
            number = int(''.join(number_parts[1:]))
            end_call(switchboards, area_code, number)

        elif len(split_command) >= 1 and split_command[0].lower() == DISPLAY:
            display(switchboards)

        s = input('Enter command: ')
