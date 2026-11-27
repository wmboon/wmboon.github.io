# Writes _cv/papers.json (the paper list for the CV) from the paper posts.
# Called by _scripts/build_cv.sh; run from the website root.
require "yaml"
require "json"
require "date"

papers = %w[papers proceedings preprints].flat_map do |cat|
  Dir["#{cat}/_posts/*.md"].map do |f|
    fm = YAML.safe_load(File.read(f)[/\A---\n(.*?)\n---/m, 1], permitted_classes: [Date]) || {}
    date = fm["date"] || Date.parse(File.basename(f)[0, 10])
    { "category" => cat, "date" => date.to_s[0, 10],
      "title" => fm["full_title"] || fm["title"], "authors" => fm["authors"],
      "journal" => fm["journal"], "doi" => fm["doi"], "arxiv" => fm["arxiv"]&.to_s }
  end.sort_by { |p| p["date"] }.reverse
end
File.write("_cv/papers.json", JSON.pretty_generate(papers) + "\n")
puts "Wrote _cv/papers.json (#{papers.size} papers)"
