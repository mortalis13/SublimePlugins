"""
Obtains a difference of the lines between 2 blocks inside the current view
The 2 blocks of lines are separated by an empty line
difference = block1 - block2
`direction` = [0, 1, 2] => [all, a-b, b-a]
"""
import sublime, sublime_plugin

class SubtractLinesInViewCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    direction = 0
    
    minuend_lines = []
    subtrahend_lines = []
    
    view = self.view
    r = sublime.Region(0, view.size())
    lines = view.lines(r)
    
    first_part = True
    for line in lines:
      text = view.substr(line).strip()
      
      if len(text) == 0:
        first_part = False
        
      if first_part:
        if not len(text) == 0:
          minuend_lines.append(text)
      else:
        if not len(text) == 0:
          subtrahend_lines.append(text)
    
    difference_lines = []
    difference_text = ''
    
    difference_text += '[a-b]\n\n'
    difference_lines = list(set(minuend_lines) - set(subtrahend_lines))
    difference_lines.sort(key=str.lower)
    for difference_line in difference_lines:
      difference_text += difference_line + '\n'
    
    if direction == 0 or direction == 2:
      difference_text += '\n----\n\n[b-a]\n\n'
      difference_lines = list(set(minuend_lines) - set(subtrahend_lines))
      difference_lines.sort(key=str.lower)
      for difference_line in difference_lines:
        difference_text += difference_line + '\n'
      
    result_view = view.window().new_file()
    result_view.run_command('insert', {"characters": difference_text})
