"""
file:network.py
author:zeel Patel
date: 10/4/23
section:44
email:zeelp1@umbc.edu
"""

import json
import csv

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

# connecting switchboards and making sure one ormore switchboards don't exist
def connect_switchboards(switchboards, area_1, area_2): # switchboard is main dictionary 
    if area_1 not in switchboards or area_2 not in switchboards:
        print("Error: One or more switchboards do not exist.")
        return

    # Check if the switchboards are already connected
    if area_2 in switchboards[area_1]['trunk_lines']:
        print(f"Switchboards {area_1} and {area_2} are already connected.")
        return

    # Connect switchboards in both directions
    switchboards[area_1]['trunk_lines'].append(area_2)
    switchboards[area_2]['trunk_lines'].append(area_1)

    print(f"Switchboards {area_1} and {area_2} are now connected.")

#adding a switchboard and connecting are codes and trunk lines together
def add_switchboard(switchboards, area_code):
    if area_code not in switchboards:
        switchboards[area_code] = {'trunk_lines': [], 'phones': {}}
    else:
        print("Area code already added!")


def add_phone(switchboards, area_code, phone_number):# adding numbers with area codes and putting them through switchboard 
    if area_code in switchboards:
        switchboards[area_code]['phones'][phone_number] = {'connected_to': None, 'call_status': 'not in use'}



def save_network(switchboards, phone_connections, file_name):
    with open(file_name, 'w') as file:
        data_to_save = {'switchboards': switchboards, 'phone_connections': phone_connections}
        json.dump(data_to_save, file, indent=2)
        print(f"Network saved to {file_name}.")

# extract data and loads it from the file here
def load_network(file_name):
    switchboards = None
    phone_connections = None

    with open(file_name, 'r') as file:
        data = json.load(file)
        print(f"Network loaded from {file_name}.")
        switchboards = data.get('switchboards')
        phone_connections = data.get('phone_connections')

    return switchboards, phone_connections


# phones getting connected and retunes to satrt call
def connect_phones(switchboards, start_area, end_area, start_number, end_number):
    visited = {}
    for place in switchboards:
        visited[place] = False

    return start_call(switchboards, start_area, end_area, visited)

def start_call(switchboards, current_area, end_area, visited):
    if current_area == end_area:
        # If we've reached the end, return the path with the end_area
        return [end_area]

    visited[current_area] = True

    for next_area in switchboards[current_area]['trunk_lines']:
        if not visited[next_area]:
            # Recursively explore the next area
            path = start_call(switchboards, next_area, end_area, visited)

            if path:
                # If a path is found, prepend the current_area and return the path
                return [current_area] + path

    visited[current_area] = False
    # If no path is found, return an empty list
    return []




def end_call(switchboards, start_area, start_number):

    # Check if the phone number exists in the network
    if start_area not in switchboards:
        print(f"Error:{start_area} not in switchboards")
        return
    if start_number not in switchboards[start_area]['phones']:
        print(f"Error: Phone number {start_number} does not exist.")
        return
    # Check if the phone is in a call

    if switchboards[start_area]['phones'][start_number]['connected_to'] is None:
        print(f"{start_number} is not in a call")
        return

    end_number = switchboards[start_area]['phones'][start_number]['connected_to']
    end_area = 0
    for area in switchboards:
        for phones in switchboards[area]['phones']:
            if phones == end_number:
                end_area = area
    switchboards[end_area]['phones'][end_number]['connected_to'] = None
    switchboards[start_area]['phones'][start_number]['connected_to'] = None


def call(switchboards, start_area, end_area, start_num, end_num):
    switchboards[start_area]['phones'][start_num]['connected_to'] = end_num
    switchboards[end_area]['phones'][end_num]['connected_to'] = start_num


def display(switchboards):
    print("Switchboards:")
    for area in switchboards:
        print('Switchboard with area code:', area)

        # Display trunk lines
        print("    Trunk lines are:")
        for trunk_line in switchboards[area]['trunk_lines']:
            print(f"      Trunk line connection to: {trunk_line}")

        # Display local phone numbers and their connections
        print("    Local phone numbers are:")

        for phone_number, phone_info in switchboards[area]['phones'].items():
            connected_to = phone_info['connected_to']

            if connected_to is None:
                print(f"    Phone with number: {phone_number} is not in use.")
            else:
                print(f"    Phone with number: {phone_number} is connected to {connected_to}")

# main function 
if __name__ == '__main__':
    switchboards = {}
    phone_connections = {}

    s = input('Enter command: ')
    while s.strip().lower() != QUIT:
        split_command = s.split()
        if len(split_command) == 3 and split_command[0].lower() == SWITCH_CONNECT:
            area_1 = int(split_command[1])
            area_2 = int(split_command[2])
            connect_switchboards(switchboards, area_1, area_2)
        elif len(split_command) == 2 and split_command[0].lower() == SWITCH_ADD:
            add_switchboard(switchboards, int(split_command[1]))
        elif len(split_command) == 2 and split_command[0].lower() == PHONE_ADD:
            number_parts = split_command[1].split(HYPHEN)
            area_code = int(number_parts[0])
            phone_number = int(''.join(number_parts[1:]))
            add_phone(switchboards, area_code, phone_number)
        elif len(split_command) == 2 and split_command[0].lower() == NETWORK_SAVE:
            save_network(switchboards, phone_connections, split_command[1])
            print(f'Network saved to {split_command[1]}.')
        elif len(split_command) == 2 and split_command[0].lower() == NETWORK_LOAD:
            switchboards, phone_connections = load_network(split_command[1])
        elif len(split_command) == 3 and split_command[0].lower() == START_CALL:
            src_number_parts = split_command[1].split(HYPHEN)
            src_area_code = int(src_number_parts[0])
            src_number = int(''.join(src_number_parts[1:]))

            dest_number_parts = split_command[2].split(HYPHEN)
            dest_area_code = int(dest_number_parts[0])
            dest_number = int(''.join(dest_number_parts[1:]))

            path = connect_phones(switchboards, src_area_code, dest_area_code, src_number, dest_number)

            if path:
                call(switchboards, path[0], path[-1], src_number, dest_number)
            else:
                print("no connection")

        elif len(split_command) == 2 and split_command[0].lower() == END_CALL:
            number_parts = split_command[1].split(HYPHEN)
            area_code = int(number_parts[0])
            number = int(''.join(number_parts[1:]))
            end_call(switchboards, area_code, number)

        elif split_command[0].lower() == DISPLAY:  # Add this section for the display command
            display(switchboards)

        s = input('Enter command: ')

    # Save the network before exiting
    save_network(switchboards, phone_connections, 'test.net')