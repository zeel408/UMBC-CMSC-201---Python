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


def connect_switchboards(switchboards, area_1, area_2, max_connections):
    # ... (unchanged)

    # Introduce the "connections_used" attribute to each trunk line
    switchboards[area_1]['trunk_lines'][area_2] = {'connections_used': 0, 'max_connections': max_connections}
    switchboards[area_2]['trunk_lines'][area_1] = {'connections_used': 0, 'max_connections': max_connections}

    print(f"Switchboards {area_1} and {area_2} are now connected with {max_connections} trunk lines.")


def add_switchboard(switchboards, area_code):
    if area_code not in switchboards:
        switchboards[area_code] = {'trunk_lines': [], 'phones': {}}
    else:
        print("Area code already added!")


def add_phone(switchboards, area_code, phone_number):
    if area_code in switchboards:
        switchboards[area_code]['phones'][phone_number] = {}



def save_network(switchboards, phone_connections, file_name):
    with open(file_name, 'w') as file:
        data_to_save = {'switchboards': switchboards, 'phone_connections': phone_connections}
        json.dump(data_to_save, file, indent=2)
        print(f"Network saved to {file_name}")


def load_network(file_name):
    switchboards = None
    phone_connections = None

    with open(file_name, 'r') as file:
        data = json.load(file)
        print(f"Network loaded from {file_name}.")
        switchboards = data.get('switchboards')
        phone_connections = data.get('phone_connections')

    return switchboards, phone_connections




def connect_phones(switchboards, start_area, end_area, start_number, end_number, visited):
    visited = {}
    for place in switchboard:
        visited[place] = False

    return start_call(switchboards, start_area, start_number, end_area, end_number, visited)



def start_call(switchboards, current_area, end_area, visited):
    # ... (unchanged)

    for next_area in switchboards[current_area]['trunk_lines']:
        if not visited[next_area]:
            # Check if the trunk line has available connections
            if switchboards[current_area]['trunk_lines'][next_area]['connections_used'] < switchboards[current_area]['trunk_lines'][next_area]['max_connections']:
                # Increment the connections_used for the current trunk line
                switchboards[current_area]['trunk_lines'][next_area]['connections_used'] += 1
                # Recursively explore the next area
                path = start_call(switchboards, next_area, end_area, visited)
                
                if path:
                    # If a path is found, prepend the current_area and return the path
                    return [current_area] + path
                else:
                    # If no path is found, decrement the connections_used
                    switchboards[current_area]['trunk_lines'][next_area]['connections_used'] -= 1

    visited[current_area] = False
    # If no path is found, return an empty list
    return []


def end_call(switchboards, start_area, start_number):
    # ... (unchanged)

    for connected_phone in phone_connections[start_phone]:
        connected_area, connected_number = connected_phone.split('-')
        connected_area = int(connected_area)
        connected_number = int(connected_number)

        if connected_area in switchboards:
            if connected_number in switchboards[connected_area]['phones']:
                switchboards[connected_area]['phones'][connected_number]['call_status'] = 'not in use'
                
                # Decrement the connections_used for the trunk line
                switchboards[start_area]['trunk_lines'][connected_area]['connections_used'] -= 1
                switchboards[connected_area]['trunk_lines'][start_area]['connections_used'] -= 1

    # Clear the ongoing calls for the specified phone
    phone_connections[start_phone] = []

    print(f"Call ended for {start_phone}.")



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
        for phone_number, connection_info in switchboards[area]['phones'].items():
            if 'connected_to' in connection_info:
                connected_to_area, connected_to_number = connection_info['connected_to'].split('-')
                print(f"      Phone with number: {phone_number} is connected to {connected_to_area}-{connected_to_number}")
            else:
                print(f"      Phone with number: {phone_number} is not in use.")


if __name__ == '__main__':
    switchboards = {}
    phone_connections = []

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
            start_call(switchboards, src_area_code, src_number, dest_area_code, dest_number)

        

    
    max_connections = int(input('Enter the maximum number of calls allowed on a single trunk line: '))

    s = input('Enter command: ')
    while s.strip().lower() != QUIT:
        s = input('Enter command: ')

    # Save the network before exiting
    save_network(switchboards, phone_connections, 'test.net')
