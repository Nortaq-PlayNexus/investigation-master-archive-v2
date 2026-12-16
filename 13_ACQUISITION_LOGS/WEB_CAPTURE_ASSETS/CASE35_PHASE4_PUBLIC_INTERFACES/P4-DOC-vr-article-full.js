Polymer({
  is: 'article-full',
  properties: {
    model: {
      type: Object
    },
    staticDataWasParsed: {
      type: Boolean,
      value: false
    },
    pageNumber: Number,
    speakers: {
      type: Array,
      value: []
    },
    section: {
      type: String,
      value: []
    },
    pdfUrl: String,
    lastNumPara: String
  },
  checkTocClick: function(e) {
    var poly = this;
    var node = e.target;
    while (node.tagName != null) {
      if (node.tagName == "BLOCK" &&
        node.className.indexOf("toc-entry") == 0) {
        var txt = node.querySelector("INLINE.text");
        var matched = false;
        var toMatch = txt.innerText.toLowerCase().split("’")
          .join("'").trim();
        this.vPosLookup.sections.forEach(function(section) {
          if (section.title.toLowerCase().split("’")
            .join("'").trim() == toMatch) {
            poly.scrollToVpos(section.vPos, toMatch)
            matched = true;
          }
        });
        if (!matched) {
          console.log("missed - " +
            txt.innerText.toLowerCase().trim());
        }
      }
      node = node.parentNode;
    }
  },
  populateHtml: null,
  doReportTableImport: null,
  handleAddToCart: function() {
    lwb.info("'{0}' added to your shopping cart".format(lwb
      .citationHandleToText()));
    this.fire('cart-changed');
    var truncated = document
      .querySelector('judgment[truncated="true"]') != null;
    truncated |= document
    .querySelector('doc[truncated="true"]') != null;
    if (truncated) {
      window.location.href = "/judgment/full/0/{0}".format(lwb
        .lastUrlPart());
    }
  },
  addToCart: function(poly, e) {
    e.preventDefault();
    this.$.addToCart.body = {
      replace: false,
      items: [{
        handle: lwb
          .lastUrlPart()
      }]
    };
    this.$.addToCart.generateRequest();
  },
  replaceCart: function(poly, e) {
    e.preventDefault();
    lwb.muteNotifications = true;
    this.$.addToCart.body = {
      replace: true,
      items: [{
        handle: lwb
          .lastUrlPart()
      }]
    };
    this.$.addToCart.generateRequest();
  },
  handleAddToCartError: function(e) {
      var message = document.getElementById("contentMessage");
      message.style.display = 'block';
      message.style.color = "#5566CC";
      message.style.textAlign = "center";
      message.innerHTML = e.detail.request.xhr.response.message
      e.preventDefault();
      e.stopPropagation();
      e.cancelBubble=true;
  },
  handleLoadError: function(e) {
    e.preventDefault();
    e.stopPropagation();
    e.cancelBubble=true;
    if (this.model != null) {
      return;
      // report load issue, fail silently
    }
    var message = document.getElementById("contentMessage");
    message.style.display = 'block';
    message.style.color = "#AA2244";
    message.style.textAlign = "center";
    message.innerText = "Sorry, that case is not on the Victorian Reports site - {0}"
      .format(lwb.citationHandleToText(window.location.href));
  },
  ready: function() {
    var poly = this;
    this.populateHtml = function(e) {
      poly.model = e.currentTarget.lastResponse;
      if (poly.model.exception) {
        var ex = poly.model.exception;
        poly.$.bnMl.innerText = poly.model.exception;
        return;
      }
      if (poly.model.redirect) {
        window.location.replace(poly.model.redirect);
        return;
      }
      poly.showInternalNotice();
      if (poly.model.canViewNote) {
        lwb.info(poly.model.canViewNote);
      }
      poly.$.bnMl.populateHtml(poly.model.content);
      poly.$.ajax.removeEventListener('response',
        poly.populateHtml);
      this.fire('show-article-doi', {
        handle: poly.model.doi
      });
      poly.insertPdfOrCartButton(poly.model.inBookshelf);
      poly.parseDocument();
      poly.fixSmallCaps();
      poly.callReportTableImport();
      poly.scrollToPage();
      poly.$.container
      var docTitlePart = poly.caseName ? poly.caseName + " - " :
        "";
      var title = 'Victorian Reports | {0} {1}'.format(
        docTitlePart, poly.model.citation);
      document.title = title;
      poly.$.reportContainer.style.display = 'block';
    };
    this.$.ajax.addEventListener('response', this.populateHtml);
    this.$.ajax.addEventListener('error', this.handleLoadError);
    this.$.ajax.url = window.location.href;
    this.$.ajax.generateRequest();

    window.onscroll = function() {
      poly.handleScroll();
    };
    this.pdfUrl = window.location.href.split("/view/")
      .join("/pdf/");
  },
  fixSmallCaps: function() {
    // if (window.navigator.userAgent.indexOf("Chrome") != -1) {
    // return;
    // }
    // might as well be consistent
    var caps = document.querySelectorAll(".small-caps");
    for (var idx = 0; idx < caps.length; idx++) {
      var node = caps.item(idx);
      var applyClassNames= node.className.split(" ");
      var applyClassName = applyClassNames.filter(function(cn){return cn!='small-caps';}).join(" ");
      node.className=applyClassName;
      var txt = node.innerText;
      node.innerText = '';
      txt.split(" ").forEach(function(t) {
        if (node.childNodes.length) {
          node.appendChild(document.createTextNode(" "));
        }
        var firstLetter = t.charAt(0);
        var firstLetterElement = document.createElement("inline");
        if(firstLetter<'A'||firstLetter>'Z'){
          firstLetterElement.className = "small-caps-child";  
        }
        Polymer.dom(node).appendChild(firstLetterElement);
        firstLetterElement.innerText = firstLetter;
        var small = document.createElement("inline");
        small.className = "small-caps-child";
        Polymer.dom(node).appendChild(small);
        small.innerText = t.substring(1);
      });
    }
  },
  scrollToPage: function() {
    var poly = this;
    if (window.location.hash.indexOf("#num.para") == 0) {
      poly.async(function() {
        poly.scrollToHash();
      }, 1);
      return;
    }
    var arr = /.+-([0-9]+)/g.exec(lwb.lastUrlPart());
    if (!arr || !this.vPosLookup.pageBreaks.length) {
      return;
    }
    var pb0 = this.vPosLookup.pageBreaks[0];
    var pbTgt = arr[1];
    if (pbTgt == pb0.pageNum) {
      return;
    }
    if (window.scrollY != 0) {
      return;
    }

    this.vPosLookup.pageBreaks.forEach(function(pb) {
      if (pbTgt == pb.pageNum) {
        poly.scrollToVpos(pb.vPos, null);
      }
    });

  },
  scrollToVpos: function(vPos, title) {
    if (title) {
      window.location.href = "#" + title.split(" ").join("_");
    }
    this.async(function() {
      window.scrollTo(0, vPos - 100);
    }, 1);
  },
  insertPdfOrCartButton: function(inBookshelf) {
    var courtInfos = document.getElementsByClassName('courtInfo');
    var truncated = document
      .querySelector('judgment[truncated="true"]') != null;
    truncated |=document
    .querySelector('doc[truncated="true"]') != null;
    var insertBefore = document.querySelector('judgment');

    if (courtInfos.length > 0) {
      insertBefore = courtInfos[0];
    }
    if (insertBefore == null) {
      insertBefore = document
        .querySelector('docproponent > label');
    }
    if (insertBefore == null) {
      insertBefore = document.querySelector('.pnote');
    }
    if (truncated) {
      insertBefore = document.querySelector("#postFadeContainer");
    }
    if (!truncated) {
      var addToBookshelf = document
        .createElement('delta-bookshelf');
      Polymer.dom(insertBefore).insertBefore(addToBookshelf,
        insertBefore.firstChild);
      addToBookshelf.inBookshelf = inBookshelf;
    }
    var link = document.createElement('a');
    link.id = 'pdf-button';
    if (truncated) {
      link.setAttribute('href', "#");
      var poly = this;
      link.addEventListener("click", function(e) {
        poly.replaceCart(poly, e);
      });
    } else {
      link.setAttribute('href', this.pdfUrl);
      link.style.float = 'right';
      link.style.fontSize = '0.9em';
    }

    if (truncated) {
      link.innerHTML = '<paper-button raised >Full Version</paper-button>';
      Polymer.dom(link).classList.add("call-to-action");
      Polymer.dom(insertBefore).insertBefore(link,
        insertBefore.firstChild);
    } else {
      link.innerHTML = '<paper-button raised style="font-size: 0.85em;">Download PDF</paper-button>';
      Polymer.dom(insertBefore)
        .insertBefore(link, addToBookshelf);
    }
    if (truncated) {
      /*
       * var linkSubscribe = document.createElement('a'); linkSubscribe.href =
       * "/subscribe-online"; linkSubscribe.id = 'link-subscribe-button';
       * Polymer.dom(linkSubscribe).classList .add("alt-call-to-action");
       * linkSubscribe.innerHTML = '<paper-button raised >Subscribe</paper-button>';
       * Polymer.dom(insertBefore).insertBefore(linkSubscribe,
       * link.nextSibling);
       */
    }
    if (this.model.internal) {
      var linkCompare = document.createElement('a');
      linkCompare.id = 'link-compare-button';
      linkCompare.setAttribute('href', this.pdfUrl.split("/pdf/")
        .join("/compare/"));
      linkCompare.style.float = 'right';
      linkCompare.style.fontSize = '0.9em';
      linkCompare.innerHTML = '<paper-button raised style="font-size: 0.85em;">Compare with PDF</paper-button>';
      Polymer.dom(insertBefore).insertBefore(linkCompare, link);
    }

  },

  showInternalNotice: function() {
    if (!this.model.internal) {
      return;
    }
    var message = this.$.contentMessage;
    message.style.display = 'block';
    message.innerText = 'Pre-publication - LWB internal use only';
    var warnings = this.model.paginationWarnings;
    if (Array.isArray(warnings) && warnings.length) {
      var warning = document.createElement('p');
      warning.setAttribute('role', 'status');
      warning.textContent = 'Pagination warning: ' + warnings.join(' ');
      message.appendChild(warning);
    }
  },

  callReportTableImport: function() {
    var poly = this;
    this.doReportTableImport = function(e) {
      var model = e.currentTarget.lastResponse;
      var html = lwb.cleanLitigationHistory(model.content);
      Polymer.dom(poly.$.reportContainer).innerHTML = html;
      poly.$.reportAjax.removeEventListener('response',
        poly.doReportTableImport);
    };
    this.$.reportAjax.addEventListener('response',
      this.doReportTableImport);
    this.$.reportAjax.addEventListener('error', function() {
      Polymer.dom(poly.$.reportContainer).innerHTML = "";
    });
    this.$.reportAjax.url = window.location.href.split("/view/")
      .join("/report/");
    var body = {};
    this.$.reportAjax.generateRequest();
  },

  handleScroll: function() {
    this.didScroll = true;

    this.scrollToHash();
  },
  scrollToHash: function() {
    var hash = window.location.hash;
    var truncated = document
      .querySelector('judgment[truncated="true"]') != null;
    if (!truncated && hash.indexOf("#num.para") == 0) {
      if (this.lastNumPara != hash) {
        this.lastNumPara = hash;
        var e = document.getElementById(hash.substring(1));
        var to = e.getBoundingClientRect().top + window.scrollY -
          100;
        console.log("to:" + to);
        window.scrollTo(0, to);
      }
    }
  },
  parseDocument: function() {
    var mncEls = this.$.bnMl.$.container
      .getElementsByClassName('pgbrk');
    this.citation = this.model.citation;
    var nameEls = this.$.bnMl.$.container
      .getElementsByTagName('docTitle');
    this.caseName = '';
    if (nameEls.length) {
      var nameEl = nameEls[0].cloneNode(true);
      var footnote = nameEl.querySelector("inline.footnote");
      if (footnote != null) {
        footnote.parentElement.removeChild(footnote)
      }
      this.caseName = nameEl.innerText;
    }

    var courtInfoEls = this.$.bnMl.$.container
      .getElementsByClassName('courtInfo');
    var corams = courtInfoEls.length < 1 ? null : courtInfoEls[0]
      .getElementsByClassName('coram');
    this.coram = !corams || corams.length < 1 ? null :
      corams[0].innerHTML;

    this.staticDataWasParsed = true;

    this.vPosLookup = {
      pageBreaks: [],
      speakers: [],
      sections: [],
    };

    this.parsePageBreaks();
    this.parseSections();
    this.parseJudges();
    var self = this;

    if (this.vPosLookup.pageBreaks.length) {
      this.pageNumber = this.vPosLookup.pageBreaks[0].pageNum;
      this.fire('page-changed');
      this.didScroll = false;

      this.scrollInterval = setInterval(function() {
        self.handleScrollInterval();
      }, 100);
    }
    // need a timeout, otherwise we might be parsed before the
    // header is available
    setTimeout(function() {
      self.fire('static-data-parsed');
    }, 80);

  },

  parsePageBreaks: function() {
    var pageBreaks = this.$.bnMl.$.container
      .getElementsByClassName('pgbrk');
    if (pageBreaks.length) {
      var text = pageBreaks[0].getAttribute('text');
      var citation = this.model.citation;
      var firstPagebreakPage = text.replace(/.+-([0-9]+)$/, "$1");
      var firstCitationPage = citation.replace(/.+ ([0-9]+)$/,
        "$1");
      if (parseInt(firstPagebreakPage) == parseInt(firstCitationPage) + 1) {
        var pgBrk0 = document.createElement("pgbrk");
        var pgBrk0Text = text.replace(/(.+-)([0-9]+)$/, "$1" +
          firstCitationPage);
        pgBrk0.setAttribute("text", pgBrk0Text);
        var insertPoint = this.$.bnMl.$.container.firstElementChild;
        insertPoint
          .insertBefore(pgBrk0, insertPoint.firstChild);
        pageBreaks = this.$.bnMl.$.container
          .getElementsByClassName('pgbrk');
      }
    }
    for (var i = 0; i < pageBreaks.length; ++i) {
      var text = pageBreaks[i].getAttribute('text');

      if (text != null) {
        var parts = text.split('-');
        if (parts.length > 0) {
          var pageNum = parts[parts.length - 1];
          var vPos = pageBreaks[i].getBoundingClientRect().top;

          this.vPosLookup.pageBreaks.push({
            vPos: vPos,
            pageNum: pageNum
          });
        }
      }
    }

    if (this.vPosLookup.pageBreaks.length > 0) {
      this.vPosLookup.pageBreaks.sort(function(a, b) {
        return a.vPos - b.vPos;
      });
      this.vPosLookup.pageBreaks[0].vPos = 0;
    }
  },

  parseJudges: function() {
    this.vPosLookup.speakers.push({
      vPos: 0,
      speakers: []
    });
    var articles = this.$.bnMl.$.container
      .getElementsByClassName('judgment');

    for (var i = 0; i < articles.length; ++i) {
      var corams = articles[i].getElementsByClassName('coram');

      if (corams.length > 0) {
        var judges = corams[0].getElementsByTagName('judge');
        var lookup = {
          vPos: corams[0].getBoundingClientRect().top,
          speakers: [],
          coram: corams[0].innerText
        };
        for (var j = 0; j < judges.length; ++j) {
          var speaker = judges[j].innerText;
          if(speaker.indexOf("Mc")==0){
            speaker = speaker.substring(0,3)+speaker.substring(3).toLowerCase();
          }
          lookup.speakers.push(speaker);
        }

        this.vPosLookup.speakers.push(lookup);
      }
    }
  },

  parseSections: function() {
    var poly = this;
    var sections = Common.nlArray(this.$.bnMl.$.container
      .getElementsByTagName('heading'));

    sections.forEach(function(element) {
      var nameEl = element.cloneNode(true);
      var footnote = nameEl.querySelector("inline.footnote");
      if (footnote != null) {
        footnote.parentElement.removeChild(footnote);
      }
      var section = {
        vPos: element.getBoundingClientRect().top,
        title: nameEl.innerText.replace(/[\t\n ]+/g," ").trim(),
        subsection: false,
        element: element
      };

      poly.vPosLookup.sections.push(section);
    });
    var subSections = Common.nlArray(this.$.bnMl.$.container
      .querySelectorAll("p.subheading"));

    subSections.forEach(function(element) {
      var nameEl = element.cloneNode(true);
      var footnote = nameEl.querySelector("inline.footnote");
      if (footnote != null) {
        footnote.parentElement.removeChild(footnote);
      }
      var section = {
        vPos: element.getBoundingClientRect().top,
        title: nameEl.innerText.replace(/[\t\n ]+/g," ").trim(),
        subsection: true,
        element: element
      };
      if (section.title.trim().length > 0) {
        poly.vPosLookup.sections.push(section);
      }
    });
    poly.vPosLookup.sections.sort(function(s1, s2) {
      return s1.vPos - s2.vPos;
    });
  },

  handleScrollInterval: function() {
    if (this.didScroll) {
      this.didScroll = false;
      var scrollY = window.scrollY ||
        document.documentElement.scrollTop;

      // note the 120 - because info header hides content (plus
      // some fuzz)
      scrollY += 120;

      var newPageNumItem = this.itemFromScrollPos(
        this.vPosLookup.pageBreaks, scrollY);
      var newPageNum = newPageNumItem ? newPageNumItem.pageNum :
        "";
      if (newPageNum != this.pageNumber) {
        this.pageNumber = newPageNum;
        this.fire('page-changed');
      }
      var newSpeakersItem = this.itemFromScrollPos(
        this.vPosLookup.speakers, scrollY);
      var newSpeakers = newSpeakersItem ? newSpeakersItem.speakers :
        [];
      if (newSpeakers.join() != this.speakers.join()) {
        this.speakers = newSpeakers;
        this.fire('speakers-changed');
      }
      var newSectionItem = this.itemFromScrollPos(
        this.vPosLookup.sections, scrollY);
      var newSection = newSectionItem ? newSectionItem.title : "";
      if (newSection != this.section) {
        this.section = newSection;
        this.fire('section-changed');
      }

    }
    return true;
  },
  itemFromScrollPos: function(arr, scrollY) {
    for (var i = arr.length - 1; i > -1; --i) {
      var item = arr[i];
      if (scrollY >= item.vPos) {
        return item;
      }
    }
    return null;
  }
});
