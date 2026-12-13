'''
Scrolls the current view by a specified number of lines
Works as the builtin scroll_lines command, but without moving the cursor when it goes out of the visible area
'''
import sublime_plugin

class ScrollLinesFixedCommand(sublime_plugin.TextCommand):
  def run(self, edit, amount, by="lines"):
    view = self.view

    if by != "lines" or (len(self.view.sel()) == 1 and self.view.sel()[0].empty()):
      maxy = view.layout_extent()[1] - view.line_height()
      curx, cury = view.viewport_position()

      if by == "pages":
        delta = view.viewport_extent()[1]
      else:
        delta = view.line_height()

      nexty = min(max(cury - delta * amount, 0), maxy)
      view.set_viewport_position((curx, nexty))
    else:
      view.run_command("scroll_lines", {"amount": amount})
