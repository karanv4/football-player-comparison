# Player DNA | Candidate catalogue

Draft for football review, 27 December 2026. [Decisions and prototype](PLAYER_DNA_REVIEW.md) · [Squad design](SQUAD_INTELLIGENCE.md)

Each row lists four related questions about a player. A catalogue entry can become a measurement, a scouting prompt or a reason to withhold judgement. These are hypotheses. They do not represent 320 independent skills, available data fields or equal votes in a score. The old [20 dimensions](../src/types/taxonomy.ts) remain useful summaries. One summary such as press resistance needs several observations, while one observation can inform multiple explanations.

## Reading the tables

- **S** describes style and choices. **Q** describes execution. **P** describes physical evidence. **R** describes a tactical responsibility or relationship. **H** marks a hypothesis requiring human review. 
- **E** means a candidate for event data if the required fields exist. **T** requires reliable positions over time or equivalent detailed observation. **V** requires authorised footage and a defined annotation procedure. **M** requires a separately validated model. **B** requires verified body measurements or testing.
- Rows share an initial evidence route. Record a more demanding route at item level whenever necessary. No listed route guarantees sufficient data. Names are prompts for a future versioned dictionary. Use the item ID shown by row and column, e.g. D01.2. Retire duplicates before computing any scores.
- Compare opportunities within phase, zone, pressure, opponent and game state where possible. Report coverage. A player entering a different role starts a new observation window. Use dedicated reference populations for keepers.


## Dribbling and close control

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| D01 | SV | Short-touch preference | Ball separation at matched speed | Outside-foot usage | Sole usage |
| D02 | QV | Corrective touches before a turn | Readiness to reverse direction | Control through successive turns | Control in congestion |
| D03 | SV | Touch frequency at matched speed | Rhythm variation | Pause before burst | Stride adjustment approaching opponent |
| D04 | QV | Clean rhythm change | Defender commits after change | Separation after exit | Possession after exit |
| D05 | SV | Foot usage by context | Foot switching mid-carry | Inside-outside combinations | Alternating-foot lateral shifts |
| D06 | QV | Non-preferred foot control | Switching fluidity | Inside exit execution | Outside exit execution |
| D07 | SV | Shoulder feint use | Stepovers | Sole turns | La Croqueta use |
| D08 | SE | Take-on frequency | Take-on start zones | Exit direction where tagged | Take-on versus space creation |
| D09 | QV | Isolated defender beaten | Second defender escaped | Exit against touchline trap | Action available after beating opponent |
| D10 | SV | Shield-and-turn choice | Back-to-goal pivot choice | Knock-and-run choice | Re-engagement after initial exit |

## Receiving and perception

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| R01 | QV | Cushioning driven balls | Aerial control | Weak-side first touch | Control across body |
| R02 | SV | First touch forward | First touch away from pressure | Letting ball run | First-time release |
| R03 | QV | Pressure escaped by reception | Time until actionable control | Passing lanes retained | Heavy touch after difficult delivery |
| R04 | SV | Visible scans before reception | Time of last visible scan | Head turn direction | Recheck after ball travels |
| R05 | HV | Reaction to blind-side pressure | Recognition of open teammate | Anticipation of closing lane | Awareness of second defender |
| R06 | SV | Open body on receipt | Receiving on back foot | Receiving between lines side-on | Disguised reception |
| R07 | QT | Retention after pressured receipt | Turn completion under pressure | Exit from double coverage | Space gained on first action |

## Passing and creation

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| P01 | SE | Attempted pass length mix | Forward share | Lateral share | Recycling toward own goal |
| P02 | SE | Switch attempts | Through-ball attempts | Passes into box | Cutback attempts |
| P03 | SE | Passes across zones | Central progression attempts | Wide progression attempts | Deep distribution involvement |
| P04 | SE | Cross origin | Cross height mix | Early delivery share | Byline delivery share |
| P05 | QE | Completion by distance | Through-ball completion | Cross reaches teammate | Retention following switch |
| P06 | QM | Completion relative to difficulty | Added possession value | Shot quality created per delivery | Turnover exposure adjusted for difficulty |
| P07 | SV | One-touch combinations | Disguised release | Outside-foot distribution | Non-preferred foot distribution |
| P08 | RT | Line-breaking attempts | Third-player combinations | Bounce-pass support | Passing lane offered after release |
| P09 | HT | Choice among available targets | Timing of release into runs | Bypassed safer options | Tempo change with advantage |

## Carrying and progression

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| C01 | SE | Carry length mix | Forward carry share | Carries entering final third | Carries entering box |
| C02 | ST | High-speed carry frequency | Stop-start carry preference | Diagonal acceleration | Direction changes at speed |
| C03 | QT | Control at high speed | Separation while carrying | Defensive lines crossed | Possession after high-speed entry |
| C04 | ST | Carrying into open space | Drawing opponent before releasing | Carrying across pressure | Carrying away from crowded flank |
| C05 | QE | Retention after carry | Shot after carry | Pass completed after carry | Recorded dispossession after entry |

## Movement and support

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| O01 | RT | Runs behind | Runs toward ball | Diagonal channel runs | Blind-side runs |
| O02 | RT | Holding width | Overlap | Underlap | Rotation into half-space |
| O03 | RT | Near-post arrival | Far-post arrival | Cutback-zone arrival | Delayed central arrival |
| O04 | RT | Support behind carrier | Support ahead of ball | Third-player run | Outlet after regain |
| O05 | QT | Onside timing | Separation at pass release | Separation at arrival | Space reached ahead of defender |
| O06 | HM | Defenders drawn relative to baseline | Space opened for teammate | Lane opened for carrier | Value of unused run |
| O07 | RT | Pinning last line | Checking short then spinning | Vacating central lane | Attacking gap between defenders |

## Shooting and penalty area

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| F01 | SE | Shot frequency | Shot distance mix | Shot angle mix | Shot location distribution |
| F02 | SE | Headed attempt share | Non-preferred foot shots | First-time shots | Shots after dribble |
| F03 | SV | Placed finish choice | Power finish choice | Chipped finish choice | Disguised near-post choice |
| F04 | QE | Shots on target by zone | Blocked shot share | Header accuracy | First-time shot accuracy |
| F05 | QM | Conversion relative to chance quality | Placement relative to difficulty | Finishing variance across windows | Performance under close pressure |
| F06 | RV | Goalkeeper rounding | Rebound anticipation | Body position before finish | Adjustment to awkward service |

## Pressing and transitions

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| T01 | RE | Recorded pressure height | Recorded pressure frequency | Pressure zones | Pressure after documented turnover |
| T02 | RT | Curved pressing runs | Passing lane screening | Second presser support | Press from blind side |
| T03 | RT | Press on backward pass | Press on heavy touch | Touchline trap engagement | Press on keeper receipt |
| T04 | QT | Time to close down | Opposition forced back during press | Regain after pressure | Space conceded behind press |
| T05 | RT | Counterpress participation | Immediate recovery run | Delay of counterattack | Protection behind attack |
| T06 | SE | First pass after regain | Immediate forward carry after regain | Early switch after regain | Secure recycle after regain |
| T07 | HT | Decision to abandon press | Coordination with next line | Recognising exposed side | Choosing delay over challenge |

## Defending and duels

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| B01 | SE | Tackle attempt zones | Interception locations | Clearance locations | Block locations |
| B02 | QE | Ground duel success | Aerial duel success | Fouls per challenge | Recorded possession won after duel |
| B03 | RT | Stepping out of line | Holding line | Covering partner | Tracking runner |
| B04 | RT | Near-post protection | Far-post protection | Cutback-lane protection | Central goal-side occupation |
| B05 | QT | Recovery against through ball | Delay until support arrives | Showing attacker wide | Preventing turn on receipt |
| B06 | HT | Potential lane denial | Run deterred by positioning | Cover shadow effectiveness | Offside coordination |
| B07 | QV | Standing tackle control | Sliding tackle control | Clearance under pressure | Defensive header direction |
| B08 | RT | Defending high line | Wide isolation exposure | Box defence exposure | Open-field recovery exposure |

## Athletic and aerial evidence

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| A01 | PT | Peak sustained speed | Early acceleration | Braking intensity | Reacceleration after turn |
| A02 | PT | Sprint count per active minute | Repeated sprint bouts | Distance at high speed | Recovery between efforts |
| A03 | PT | Speed in possession | Speed without possession | Late-match running change | Lateral movement speed |
| A04 | PB | Verified height | Standing reach | Tested jump reach | Tested change-of-direction time |
| A05 | QV | Balance through contact | Shielding under contact | Aerial timing | Landing and second-action readiness |
| A06 | RV | Aerial target involvement | Flick-on preference | Directed knockdown preference | Aerial hold-up play |

## Set pieces

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| S01 | SE | Corner delivery side | Inswing selection | Outswing selection | Short corner choice |
| S02 | SE | Direct free-kick attempts | Indirect delivery zones | Penalty placement | Long throw involvement |
| S03 | RT | Attacking blocker runs | Decoy movement | Marking assignment | Second-ball positioning |
| S04 | QE | First contact won | Delivery reaches target zone | Direct free-kick accuracy | Penalty conversion with sample size |

## Goalkeeping

| Row | Lens | .1 | .2 | .3 | .4 |
|---|---|---|---|---|---|
| G01 | SE | Short restart choice | Long distribution choice | Throw distribution share | Pass destination zones |
| G02 | QE | Short distribution completion | Long distribution completion | Recorded saves by zone | Claim success when attempted |
| G03 | RT | Starting depth | Support angle to centre-backs | Sweeping decisions | Line adjustment to ball pressure |
| G04 | QV | Handling cleanly | Parry direction | One-on-one technique | Reaction to deflections |
| G05 | QT | Reach at cross arrival | Interception timing outside box | Closing angle in one-on-ones | Recovery to goal line |
| G06 | QM | Goals prevented versus post-shot quality | Claim difficulty adjustment | Sweeping opportunity conversion | Distribution under pressure versus expectation |
| G07 | RV | Organising wall | Managing corner traffic | Communication with back line | Restart tempo selection |
| G08 | SV | Set position before shot | Punch versus catch choice | Rush versus hold choice | Foot versus hand save technique |
| G09 | HV | Crossing decision review | Risk on back-pass receipt | Reading through balls | Response to blocked sightline |
| G10 | RT | Space covered behind line | Availability during build-up | Position against cutback | Position against far-post delivery |
| G11 | QV | Low shot handling | High shot handling | Second-save readiness | Footwork before dive |
