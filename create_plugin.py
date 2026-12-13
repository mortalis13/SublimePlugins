"""
Creates a new Sublime Text plugin from a template
Places new plugin to /Packages/user_plugins/plugin_name.py,
Adds a new command to /Packages/User/Default.sublime-commands with a readable name
The new command can be called from the Command Palette by its full name
"""
import sublime_plugin
import os
import re

from user_modules.general_functions import *

PLUGIN_TEMPLATE = '''
import sublime, sublime_plugin

class {command_name}Command(sublime_plugin.TextCommand):
  def run(self, edit):
    print('{plugin_name}')
    view = self.view
    window = view.window()
'''

COMMAND_TEMPLATE = '''
    {{
      "command": "{plugin_name}",
      "caption": "{plugin_caption}"
    }},
'''

PLUGINS_FOLDER = 'user_plugins'
COMMANDS_FILE = '/User/Default.sublime-commands'

class CreatePluginCommand(sublime_plugin.WindowCommand):
  def run(self):
    view = self.window.show_input_panel('Plugin Name: ', '', self.on_done, None, None)
    
  def on_done(self, plugin_name):
    packages_folder = self.window.extract_variables()['packages']
    plugins_path = os.path.normpath(packages_folder + '/' + PLUGINS_FOLDER) + '/'
    
    text = PLUGIN_TEMPLATE.format(command_name=plugin_class_name(plugin_name), plugin_name=plugin_name)
    
    plugin_file_name = plugin_name + '.py'
    with open(plugins_path + plugin_file_name, 'w', encoding='utf-8') as file:
      file.write(text.lstrip())
    
    print('New plugin created: ' + plugin_file_name)
    
    self.window.open_file(plugins_path + plugin_file_name)
    self.add_command_to_palette(plugin_name)
  
  def add_command_to_palette(self, plugin_name):
    packages_folder = self.window.extract_variables()['packages']
    commands_file_path = packages_folder + COMMANDS_FILE
    
    new_command = COMMAND_TEMPLATE.format(plugin_name=plugin_name, plugin_caption=plugin_caption_name(plugin_name))
    
    with open(commands_file_path, 'r', encoding='utf-8') as commands_file:
      commands_text = commands_file.read()
    
    ins_pt = commands_text.index('[') + 1
    commands_text = insert_substring(commands_text, ins_pt, new_command.rstrip())
    
    with open(commands_file_path, 'w', encoding='utf-8') as commands_file:
      commands_file.write(commands_text)
  

def rx_repl_class(match):
  return match.group(1).upper()

def rx_repl_caption(match):
  return ' ' + match.group(1).upper()

def plugin_class_name(text):
  pat = '_(.)'
  res = re.sub(pat, rx_repl_class, text)
  res = title_uppercase_first(res)
  return res

def plugin_caption_name(text):
  pat = '_(.)'
  res = re.sub(pat, rx_repl_caption, text)
  res = title_uppercase_first(res)
  return res

def insert_substring(text, index, subtext):
  return text[:index] + subtext + text[index:]
