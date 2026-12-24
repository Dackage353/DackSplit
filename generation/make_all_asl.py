import csv
import os
from string import Template


output_directory = 'output'
IS_RELEASE = False
RELEASE_TEXT = """/*
Dackage's SM64 LiveSplit AutoSplitter v1.4.1 (Super Mario 64, US)

Github repository:
https://github.com/Dackage353/Dackage-s-SM64-LiveSplit-AutoSplitter
*/"""

UNOFFICIAL_TEXT = """/*
This is not an official release and, as such, is not well tested. Proceed with caution.
*/"""


def write_output(file_name, output):
    os.makedirs(output_directory, exist_ok=True)
    file_path = os.path.join(output_directory, file_name)

    with open(file_path, 'w', encoding='utf-8') as output_file:
        output_file.write(output)
        
    print(f"made {file_name}")


if __name__ == '__main__':
    with open('extra_options.tmpl', encoding='utf-8') as file:
        extra_options = Template(file.read())

    with open('extra_options_debug.tmpl', encoding='utf-8') as file:
        extra_options_debug = Template(file.read())

    with open('aglab_igt.tmpl', encoding='utf-8') as file:
        aglab_igt = Template(file.read())

    with open('aglab_igt_debug.tmpl', encoding='utf-8') as file:
        aglab_igt_debug = Template(file.read())

    with open('basic.tmpl', encoding='utf-8') as file:
        basic = Template(file.read())

    with open('basic_debug.tmpl', encoding='utf-8') as file:
        basic_debug = Template(file.read())

    with open('addresses.csv', newline='', encoding='utf-8') as file:
        for row in csv.DictReader(file):
            main_file_name = f"AutoSplitter for {row['name']} ({row['version']}).asl"
            reader_file_name = f"Debug for {row['name']} ({row['version']}).asl"

            substitutions = {
                    **row,
                    'Release': RELEASE_TEXT if IS_RELEASE else UNOFFICIAL_TEXT
                }

            if row['type'] == 'extra options':
                write_output(main_file_name, extra_options.substitute(**substitutions))
                write_output(reader_file_name, extra_options_debug.substitute(**substitutions))

            elif row['type'] == 'aglab igt':
                write_output(main_file_name, aglab_igt.substitute(**substitutions))
                write_output(reader_file_name, aglab_igt_debug.substitute(**substitutions))

            elif row['type'] == 'basic':
                write_output(main_file_name, basic.substitute(**substitutions))
                write_output(reader_file_name, basic_debug.substitute(**substitutions))