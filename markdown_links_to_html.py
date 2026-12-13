"""
Converts a link from Markdown to HTML element
"""
import re
import sublime
import sublime_plugin

LINK_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)')

class MarkdownLinksToHtmlCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    selections = list(self.view.sel())
    targets = [region for region in selections if not region.empty()]

    if not targets:
      targets = [sublime.Region(0, self.view.size())]

    # Replace from the end so earlier selections keep their positions.
    for region in reversed(targets):
      text = self.view.substr(region)
      converted = LINK_PATTERN.sub(self._to_html, text)
      self.view.replace(edit, region, converted)

  @staticmethod
  def _to_html(match):
    label, url, title = match.groups()

    # Escape characters that could break HTML attributes or text.
    label = (label.replace("&", "&amp;")
          .replace("<", "&lt;")
          .replace(">", "&gt;"))
    url = (url.replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;"))

    title_attr = ""
    if title is not None:
      safe_title = (title.replace("&", "&amp;")
              .replace('"', "&quot;")
              .replace("<", "&lt;")
              .replace(">", "&gt;"))
      title_attr = ' title="{}"'.format(safe_title)

    return '<a href="{}"{}>{}</a>'.format(url, title_attr, label)
