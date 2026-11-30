/* DBW Wisco store settings. Edit this file to change contact info, reps and videos.
   Nothing here needs a rebuild: save, commit, done. */
window.WISCO = {
  // Every order, pricing request and question lands here.
  orderEmail: "fgreco@diamondbladewarehouse.com",
  managerName: "Frank Greco",
  managerTitle: "General Sales Manager of the Wisconsin division",
  salesManager: "Adam West, Sales Manager",

  // How prices work on the site.
  //   "account"  = the site shows one list price. Nobody is charged list: the order is billed at the
  //                customer's account price, and the rep confirms it. A rep's reorder link can carry
  //                that customer's own prices.
  //   "brackets" = the site shows quantity prices and prices the order itself. (Needs a catalog built
  //                with six different --tiers.)
  //   "range"    = every blade shows a price range. The site never commits to a price. The rep sets the
  //                number and confirms it before it ships. (Needs a catalog built with --range.)
  //   "private"  = no price is shown anywhere. The customer picks blades and sends the order; the rep sets
  //                the price. A rep link can still carry one customer's own prices. (Needs a catalog built
  //                with --private, so no price is in the public files at all.)
  priceMode: "private",

  // Who an order goes to.
  //   "both"    = every email and every text goes to you AND the customer's rep, together.
  //   "manager" = every text and every email comes to you. The customer's rep is copied on the email.
  //   "rep"     = it goes to the rep. You are copied on the email, and texts go to the rep's cell.
  //   "reponly" = it goes to the customer's rep and nobody else. No copy, no group text, no other name on a rep's page.
  //               With no rep picked (the main page) it still comes to you.
  ordersTo: "reponly",
  // Accounts with no activity for this many days are yours to reassign. Printed on every order as a reminder.
  inactiveDays: 18,

  // Extra people copied on every emailed order (optional), e.g. ["someone@diamondbladewarehouse.com"].
  alsoCopy: ["awest@diamondbladewarehouse.com"],   // Adam West, Sales Manager
  // Shown next to "Text Frank".
  textDisplay: "(414) 213-0084",
  // Cell that receives texted orders, digits only with country code. "" hides the Text button.
  textNumber: "+14142130084",

  // Optional Formspree form URL (what bestsolutionpolish.com uses). When set, "Send" posts
  // straight to your inbox instead of opening the customer's email app.
  formEndpoint: "",

  // "Pick your salesman". name = the PHONE NAME customers know. photo = file in wisco/brand/reps/ (optional).
  // Replace this list with the real phone-name roster. No real last names unless they sell under them.
  // This is the current roster from the sales board (13 people). Keep it in step with the board.
  // Text a customer  .../wisco/?rep=snacks  and that rep is pre-picked and greets them on the home page.
  // email   = where that rep's orders go. Leave "" and their orders go to orderEmail above.
  // cell    = where "Text it" goes for that rep, digits with country code, e.g. "+14145550100". "" = your cell.
  // manager = that rep's manager's email. They get a copy. You (orderEmail) are always copied.
  // aka     = old nicknames, so links already texted out keep working.
  // title   = shown in place of "Your Blade Guy" (optional). national: true = their page carries the United States logo.
  // solo: true = everything from their page goes to them alone. Nobody else is named, copied or offered as a choice.
  reps: [
    { name: "Big Frank Greco", photo: "frank.webp", email: "", cell: "", manager: "", aka: ["frankgreco", "frank", "bigfrank"] },
    { name: "John Anthony", photo: "johnanthony.webp", email: "janthony@diamondbladewarehouse.com", cell: "+14143630323", manager: "", aka: ["johnanthony", "ronny", "ronny-b", "john-anthony"] },
    { name: "Adam West", photo: "adamwest.webp", email: "awest@diamondbladewarehouse.com", cell: "+14143665237", manager: "", aka: ["adamwest", "batman", "adam-west"] },
    { name: "Adam Misurek", photo: "adammisurek.webp", email: "amisurek@diamondbladewarehouse.com", cell: "+14145207257", manager: "", aka: ["adammisurek", "miz"] },
    { name: "Joe Deruki", photo: "joederuki.webp", email: "jderuki@diamondbladewarehouse.com", cell: "+12629579839", manager: "", aka: ["joederuki", "joeyderuki", "joe-deruki", "snacks", "joey-deruki", "joey-the-stinger-deruki"] },
    { name: "T.J. Sutton", photo: "tjsutton.webp", email: "tsutton@diamondbladewarehouse.com", cell: "+12624200326", manager: "", aka: ["tjsutton", "tj"] },
    { name: "JB Baemert", photo: "jbbaemert.webp", email: "jbaemert@diamondbladewarehouse.com", cell: "+14149168672", manager: "", aka: ["jbbaemert", "jb", "jb-bammert", "jb-baemmert"] },
    { name: "Robert Redman", photo: "robertredman.webp", email: "rredman@diamondbladewarehouse.com", cell: "+14145731192", manager: "", aka: ["robertredman", "cutty", "rob-redman", "robert-redman"] },
    { name: "Kerry Smith", photo: "kerrysmith.webp", email: "ksmith@diamondbladewarehouse.com", cell: "+14144037004", manager: "", aka: ["kerrysmith", "kerry"] },
    { name: "Geoff Nurse", photo: "geoffnurse.webp", email: "gnurse@diamondbladewarehouse.com", cell: "+14142544197", manager: "", aka: ["geoffnurse", "geoff", "jeff"] },
    { name: "Joyner Lucas", photo: "joynerlucas.webp", email: "lmillan@diamondbladewarehouse.com", cell: "+14142161941", manager: "", aka: ["joynerlucas", "joyner", "joyner-lucas", "luismillan", "luis", "luis-milan"] },
    { name: "Michael Gerald", photo: "michaelgerald.webp", email: "mgerald@diamondbladewarehouse.com", cell: "+18035240565", manager: "", aka: ["michaelgerald", "michael-gerald", "michael"] },
    { name: "Jeff Johnson", title: "National Sales Director", national: true, solo: true, photo: "jeffjohnson.webp", email: "jjohnson@diamondbladewarehouse.com", cell: "+18475297584", manager: "", aka: ["jeffjohnson", "jeff-johnson", "jjohnson"] },
    { name: "Christian Tuska", title: "Regional Sales Manager and Equipment & Parts Specialist", national: true, solo: true, photo: "christiantuska.webp", email: "ctuska@diamondbladewarehouse.com", cell: "+12627054478", manager: "", aka: ["christiantuska", "christian-tuska", "christian", "ctuska"] },
    { name: "Les", photo: "les.webp", email: "lkubeny@diamondbladewarehouse.com", cell: "+14142072487", manager: "", aka: ["les"] }
  ],


  // How the customer wants to pay. No card or bank numbers are ever typed into the site.
  payments: [
    "Net 30 terms",
    "Net 45 terms",
    "Card on file",
    "Call me for a new card",
    "ACH",
    "Check by phone",
    "Not sure, have my rep call"
  ],

  // Quantity price breaks a customer can ask for.
  breaks: [12, 24, 36, 50, 100, 150, 200, 500],
  // The quantity buttons on Fast Reorder.
  quickQty: [12, 24, 36, 50],

  // Saw packages: [blades, saws in the package, 1 if that step also gets a better price per blade].
  sawPackages: [[15, 1, 0], [25, 1, 1], [36, 2, 0], [50, 2, 1]],
  // Walk-behind saws at or under this horsepower get the low-horsepower blades in Blade Finder.
  lowHpMax: 20,
  // Account levels, lowest to highest.
  levels: ["Contractor", "Pro", "Gold", "Distributor", "Platinum"],
  // Months (1 = January) when mix and match pricing applies. Every other month it takes
  // singleItemMin of one item to get special pricing.
  mixMonths: [3, 5, 8, 10],
  singleItemMin: 24,

  // What a customer can ask to have checked from the pricing button.
  discounts: [
    "My account-level pricing",
    "Quantity price breaks",
    "Platinum account pricing",
    "A saw package (blades plus a saw)",
    "I want to open an account"
  ],

  // Promotions. Set on: false to turn one off everywhere.
  promos: {
    cardFreeBlade: {
      on: true,
      title: "Free blade when you pay this order by card",
      text: "Pick Card on file or Call me for a new card at checkout. Your rep confirms the blade."
    }
  },

  // Rewards. Change the wording here and it changes everywhere on the site.
  rewards: {
    review: "10% off your next order",       // for leaving an honest review, good or bad
    referrer: "a free blade"                 // what the person who referred a new customer earns
  },

  // Real customer quotes only. Add them as { quote: "...", who: "Name, Company, City ST" }.
  // The section stays hidden until there is at least one.
  testimonials: [
  ],

  // Official product flyers (PDF). Key = product id (the part after #blade- in its link), value = the flyer link.
  // Only add a flyer that exists. A product with no entry shows no flyer button.
  flyers: {
    "dr-schulze-d160v-drill-stand": "https://www.diamondbladewarehouse.com/storage/app/media/blade%20flyers/D160V%20Drill%20Stand%20Flyer.pdf",
    "dr-schulze-d350r-drill-stand": "https://www.diamondbladewarehouse.com/storage/app/media/blade%20flyers/D350R%20Drill%20Stand%20Flyer.pdf",
    "dr-schulze-dk-32": "https://www.diamondbladewarehouse.com/storage/app/media/blade%20flyers/DK%2032%20Core%20Drill%20Flyer.pdf"
  },

  // Blade videos. Key = blade id (the part after #blade- in its link), value = YouTube link.
  videos: {
  }
};
