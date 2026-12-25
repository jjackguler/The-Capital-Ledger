/* City hall, in its own words: the City of Ottawa's news feed.
   We show the city's titles and dates and link to its pages. We never copy the body text.
   If the feed can't be reached, the saved list already in the page stays as it is. */
(function () {
  var FEED = 'https://ottawa.ca/en/news.rss';
  var list = document.getElementById('city-list');
  var note = document.getElementById('city-note');
  if (!list || !window.fetch || !window.DOMParser) return;
  var MONTHS = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.'];

  function text(item, tag) {
    var el = item.getElementsByTagName(tag)[0];
    return el ? (el.textContent || '').trim() : '';
  }
  function day(stamp) {
    var m = /^(\d{4})-(\d\d)-(\d\d)/.exec(stamp);
    if (m) return MONTHS[+m[2] - 1] + ' ' + (+m[3]);
    var d = new Date(stamp);
    return isNaN(d) ? '' : MONTHS[d.getMonth()] + ' ' + d.getDate();
  }

  fetch(FEED, { cache: 'no-store' })
    .then(function (r) { if (!r.ok) throw new Error('feed'); return r.text(); })
    .then(function (xml) {
      var doc = new DOMParser().parseFromString(xml, 'application/xml');
      var rows = [];
      [].slice.call(doc.getElementsByTagName('item')).forEach(function (item) {
        var title = text(item, 'title'), link = text(item, 'link'), when = day(text(item, 'pubDate'));
        if (link.charAt(0) === '/') link = 'https://ottawa.ca' + link;
        if (title && when && /^https:\/\/ottawa\.ca\//.test(link) && rows.length < 8) rows.push([when, title, link]);
      });
      if (rows.length < 3) return;
      list.textContent = '';
      rows.forEach(function (row) {
        var li = document.createElement('li'), span = document.createElement('span'), a = document.createElement('a');
        span.textContent = row[0];
        a.textContent = row[1];
        a.href = row[2];
        li.appendChild(span);
        li.appendChild(a);
        list.appendChild(li);
      });
      if (note) note.textContent = 'Titles are the city\u2019s, read from its news feed when you opened this page.';
    })
    .catch(function () { /* keep the saved list */ });
})();
