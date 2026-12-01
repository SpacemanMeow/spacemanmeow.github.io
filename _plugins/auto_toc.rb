# Build-time inline TOC — generated from the rendered h2[id] headings.
#
# Article sources no longer need a hand-written "Table of Contents" section.
# The shared post/guide/docs layouts call:
#   {{ content | auto_toc: site.data.ui[lang].table_of_contents }}
# The wide-screen left aside is still generated from h2/h3 by assets/js/main.js.
require 'cgi'

module Jekyll
  module AutoTocFilter
    H2_TAG = /<h2\b([^>]*)>(.*?)<\/h2>/mi
    ID_ATTR = /\bid\s*=\s*["']([^"']+)["']/i

    def auto_toc(input, title = nil)
      html = input.to_s
      label = title.to_s.strip
      label = 'Table of Contents' if label.empty?

      items = []
      html.scan(H2_TAG) do |attrs, inner|
        id = attrs[ID_ATTR, 1]
        next if id.nil? || id.empty?
        text = CGI.unescapeHTML(inner.gsub(/<[^>]*>/, '').gsub(/\s+/, ' ').strip)
        next if text.empty? || text == label
        items << [id, text]
      end
      return html if items.empty?

      safe_label = CGI.escapeHTML(label)
      list = items.map do |id, text|
        %(<li><a href="##{CGI.escapeHTML(id)}">#{CGI.escapeHTML(text)}</a></li>)
      end.join
      toc = %(<nav class="post__inline-toc" aria-label="#{safe_label}"><h2>#{safe_label}</h2><ul>#{list}</ul></nav>)
      toc + html
    end
  end
end

Liquid::Template.register_filter(Jekyll::AutoTocFilter)
