// ============================================================
//  SITE SETTINGS  (T. Roy: this is the only file you edit)
// ============================================================

// The same Google Apps Script web app link as the maths and English sites.
// Leave it empty ("") and scores are only saved in the browser.
const SHEET_URL = "";

const SUBJECT = "Health";            // Health scores go to the "Health Scores" tab (Apps Script code v7)
const CLASSES = ["6/1"];
const CLASS = CLASSES[0];

// Units shown on the home page. "ready: true" means the data file exists.
const UNITS = [
  { id: "01", title: "Ourselves",                   pages: "Book p.1 to 17",    icon: "🫁", ready: true  },
  { id: "02", title: "Life and Family",             pages: "Book p.18 to 31",   icon: "👨‍👩‍👧", ready: true },
  { id: "03", title: "Health Promotion",            pages: "Book p.32 to 53",   icon: "🌿", ready: true },
  { id: "04", title: "Life Safety",                 pages: "Book p.54 to 75",   icon: "⛑️", ready: true },
  { id: "05", title: "Physical Activities",         pages: "Book p.76 to 112",  icon: "🤸", ready: true },
  { id: "06", title: "Sports and Physical Fitness", pages: "Book p.113 to 147", icon: "🏐", ready: true }
];
const EXTRAS = [];
