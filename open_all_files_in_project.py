"""
Opens all files from the current project
"""
import sublime, sublime_plugin
import os
from pathlib import Path
from fnmatch import fnmatch

from user_modules.file_system_functions import *

class OpenAllFilesInProjectCommand(sublime_plugin.WindowCommand):
  def run(self):
    data = self.window.project_data()
    root_folder = data['folders'][0]['path']
    if len(root_folder) == 0:
      return

    settings = sublime.load_settings('Preferences.sublime-settings')
    
    exclude_files_patterns = exclude_folders_patterns = []
    if settings.has('file_exclude_patterns'):
      exclude_files_patterns = settings.get('file_exclude_patterns')
    if settings.has('folder_exclude_patterns'):
      exclude_folders_patterns = settings.get('folder_exclude_patterns')
    
    root_folder = os.path.normpath(root_folder)
      
    files = get_filepaths_in_tree(root_folder)
    for file_path in files:
      file_path = os.path.normpath(file_path)
      
      if any(pattern for pattern in exclude_files_patterns if fnmatch(file_path, pattern)): continue
      path_parts = Path(file_path).relative_to(Path(root_folder)).parts
      if len(path_parts) > 1:
        folder = path_parts[0]
        if any(pattern for pattern in exclude_folders_patterns if fnmatch(folder, pattern)): continue

      self.window.open_file(file_path)
