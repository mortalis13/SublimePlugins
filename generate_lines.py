'''
Creates numbered lines with a static prefix
Usage:
  type a prefix: abc
  run the command and enter a numeric range: 5 20
  lines abc5 to abc 20 will be generated
'''
import sublime_plugin

class GenerateLinesCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view.window().show_input_panel('Pattern: ', '', self.on_done, None, None)
    
  def on_done(self, pattern):
    args = pattern.split(' ')
    
    res = ''
    prefix = ''
    
    start = int(args[0])
    end = int(args[1])
    step = 1
    
    if len(args) > 2:
      step = int(args[2])
    
    view = self.view
    line_reg = view.line(view.sel()[0])
    line = view.substr(line_reg).strip()
    
    if len(line) != 0:
      prefix = line
    
    i = start
    while i <= end:
      if i == start:
        res += str(i) + '\n'
      else:
        res += prefix + str(i) + '\n'
      i += step
      
    view.run_command('insert', {"characters": res})
    