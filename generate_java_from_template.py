"""
Creates Java classes from a template
"""
import sublime, sublime_plugin

TEMPLATE = '''
package {package};

public class {class_name} {{
  
}}
'''

class GenerateJavaFromTemplateCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    r = sublime.Region(0, view.size())
    lines = view.lines(r)
    
    out_folder = view.substr(lines[0]).strip().strip('/') + '/'
    package = view.substr(lines[1]).strip()
    
    for line in lines[2:]:
      class_name = view.substr(line).strip()
      
      with open(out_folder + class_name + '.java', 'w', encoding='utf-8') as file:
        text = TEMPLATE.format(package=package, class_name=class_name)
        file.write(text.lstrip())
