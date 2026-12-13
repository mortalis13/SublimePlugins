"""
Shows a list with projects defined in a text file
The file contains a list of project folders paths or paths to a .sublime-project file
Selecting an item from the list opens a new project window
"""
import sublime, sublime_plugin
import subprocess

PROJECTS_FILE = '/User/projects_list.lst'

class ListProjectsCommand(sublime_plugin.WindowCommand):
  def run(self):
    packages_folder = self.window.extract_variables()['packages']
    projects_list_file = packages_folder + PROJECTS_FILE
    
    with open(projects_list_file, 'r', encoding='utf-8') as file:
      projects_list = file.readlines()
    
    for i in range(0, len(projects_list)):
      projects_list[i] = projects_list[i].strip()
    
    def callback(i):
      project = projects_list[i]
      if i != -1 and project:
        subl_new(project)
        
    self.window.show_quick_panel(projects_list, callback)
    

def subl_new(project):
  subl(["-n", project])

def subl(args=[]):
    # From SideBarEnhancements
    executable_path = sublime.executable_path()
    
    if sublime.platform() == 'osx':
        app_path = executable_path[:executable_path.rfind(".app/") + 5]
        executable_path = app_path + "Contents/SharedSupport/bin/subl"
    subprocess.Popen([executable_path] + args)
    
    if sublime.platform() == "windows":
        def fix_focus():
            window = sublime.active_window()
            view = window.active_view()
            window.run_command('focus_neighboring_group')
            window.focus_view(view)
            
        sublime.set_timeout(fix_focus, 300)
