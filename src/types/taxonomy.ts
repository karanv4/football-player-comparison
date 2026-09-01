/**
 * Football Taxonomy & Domain Constants
 * Targets Premier League 2024/25 Player Profile & Role Vector Engine
 */

export type PositionCohort =
  | 'GK'
  | 'CB'
  | 'FB/WB'
  | 'DM'
  | 'CM'
  | 'AM'
  | 'Winger'
  | 'ST/CF';

export const POSITION_COHORTS: readonly PositionCohort[] = [
  'GK',
  'CB',
  'FB/WB',
  'DM',
  'CM',
  'AM',
  'Winger',
  'ST/CF',
] as const;

export type Pillar = 'STYLE' | 'LEVEL' | 'FLAIR_RISK';

export type DimensionCategory =
  | 'Attacking & Creation'
  | 'Possession & Distribution'
  | 'Defending & Physicality'
  | 'Goalkeeping';

export type DimensionId =
  | 'finishing'
  | 'shot_generation'
  | 'chance_creation'
  | 'dribbling_1v1'
  | 'box_penetration'
  | 'directness_risk'
  | 'high_pressing'
  | 'defensive_activity'
  | 'passing_range'
  | 'progressive_passing'
  | 'progressive_carrying'
  | 'ball_retention'
  | 'press_resistance'
  | 'tempo_control'
  | 'buildup_involvement'
  | 'ball_winning'
  | 'aerial_dominance'
  | 'gk_shot_stopping'
  | 'gk_sweeping'
  | 'gk_high_claiming';

export interface DimensionDefinition {
  id: DimensionId;
  name: string;
  category: DimensionCategory;
  pillar: Pillar;
  description: string;
  isGoalkeeping: boolean;
  mvpAvailable: boolean;
}

export const FOOTBALL_DIMENSIONS: Record<DimensionId, DimensionDefinition> = {
  finishing: {
    id: 'finishing',
    name: 'Finishing & Execution',
    category: 'Attacking & Creation',
    pillar: 'LEVEL',
    description: 'Precision and clinical value of shot conversion relative to quality of chances received.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  shot_generation: {
    id: 'shot_generation',
    name: 'Shot Generation & Volume',
    category: 'Attacking & Creation',
    pillar: 'STYLE',
    description: 'Frequency of generating shot attempts from open play and set pieces.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  chance_creation: {
    id: 'chance_creation',
    name: 'Chance Creation & Key Passing',
    category: 'Attacking & Creation',
    pillar: 'LEVEL',
    description: 'Direct creation of shooting opportunities for teammates through passing vision.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  dribbling_1v1: {
    id: 'dribbling_1v1',
    name: '1v1 Dribbling & Take-ons',
    category: 'Attacking & Creation',
    pillar: 'STYLE',
    description: 'Frequency and capability of beating defenders in isolated ground duels.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  box_penetration: {
    id: 'box_penetration',
    name: 'Final-Third Box Penetration',
    category: 'Attacking & Creation',
    pillar: 'STYLE',
    description: 'Establishing possession and movement presence inside the opponent 18-yard box.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  directness_risk: {
    id: 'directness_risk',
    name: 'Directness & Risk-Taking',
    category: 'Attacking & Creation',
    pillar: 'FLAIR_RISK',
    description: 'Prioritizing vertical, line-breaking actions over safe possession recycling.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  high_pressing: {
    id: 'high_pressing',
    name: 'High Pressing & Disruption',
    category: 'Defending & Physicality',
    pillar: 'STYLE',
    description: 'Defending from the front to disrupt opponent build-up in the attacking third.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  defensive_activity: {
    id: 'defensive_activity',
    name: 'Defensive Activity & Volume',
    category: 'Defending & Physicality',
    pillar: 'STYLE',
    description: 'Gross work rate and volume of defensive interventions attempted per 90.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  passing_range: {
    id: 'passing_range',
    name: 'Passing Range & Distribution',
    category: 'Possession & Distribution',
    pillar: 'LEVEL',
    description: 'Ability to complete passes accurately across all distances (short, medium, long).',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  progressive_passing: {
    id: 'progressive_passing',
    name: 'Progressive Passing',
    category: 'Possession & Distribution',
    pillar: 'STYLE',
    description: 'Moving the ball forward toward the opponent goal via progressive passes.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  progressive_carrying: {
    id: 'progressive_carrying',
    name: 'Ball Progression (Carrying)',
    category: 'Possession & Distribution',
    pillar: 'STYLE',
    description: 'Moving the ball forward significant yardage through individual ball-carrying.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  ball_retention: {
    id: 'ball_retention',
    name: 'Ball Retention & Security',
    category: 'Possession & Distribution',
    pillar: 'LEVEL',
    description: 'Protecting the ball and maintaining possession without turnovers under pressure.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  press_resistance: {
    id: 'press_resistance',
    name: 'Press Resistance',
    category: 'Possession & Distribution',
    pillar: 'LEVEL',
    description: 'Maintaining possession and finding outlets under active high pressure (Deferred).',
    isGoalkeeping: false,
    mvpAvailable: false,
  },
  tempo_control: {
    id: 'tempo_control',
    name: 'Possession & Tempo Control',
    category: 'Possession & Distribution',
    pillar: 'STYLE',
    description: 'Dictating the rhythm and volume of team possession through high-frequency touches.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  buildup_involvement: {
    id: 'buildup_involvement',
    name: 'Build-up Involvement',
    category: 'Possession & Distribution',
    pillar: 'STYLE',
    description: 'Contributing to early phase possession construction in defensive and middle thirds.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  ball_winning: {
    id: 'ball_winning',
    name: 'Ball Winning & Duel Dominance',
    category: 'Defending & Physicality',
    pillar: 'LEVEL',
    description: 'Success rate and authority in ground challenges and 50-50 duels.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  aerial_dominance: {
    id: 'aerial_dominance',
    name: 'Aerial Dominance & Duels',
    category: 'Defending & Physicality',
    pillar: 'LEVEL',
    description: 'Winning aerial challenges in open play and set pieces.',
    isGoalkeeping: false,
    mvpAvailable: true,
  },
  gk_shot_stopping: {
    id: 'gk_shot_stopping',
    name: 'Goalkeeping: Shot Stopping',
    category: 'Goalkeeping',
    pillar: 'LEVEL',
    description: 'Preventing goals from shots on target exceeding expected probability (PSxG +/-).',
    isGoalkeeping: true,
    mvpAvailable: true,
  },
  gk_sweeping: {
    id: 'gk_sweeping',
    name: 'Goalkeeping: Sweeping & Space Coverage',
    category: 'Goalkeeping',
    pillar: 'STYLE',
    description: 'Extinguishing opposition through balls and attacks outside the 18-yard box.',
    isGoalkeeping: true,
    mvpAvailable: true,
  },
  gk_high_claiming: {
    id: 'gk_high_claiming',
    name: 'Goalkeeping: High Claiming & Cross Stopping',
    category: 'Goalkeeping',
    pillar: 'LEVEL',
    description: 'Neutralizing aerial deliveries and crosses into the penalty area.',
    isGoalkeeping: true,
    mvpAvailable: true,
  },
};

export type ArchetypeId =
  // Goalkeepers
  | 'shot_stopper'
  | 'sweeper_keeper'
  | 'distributor_gk'
  | 'traditional_keeper'
  // Center Backs
  | 'ball_playing_cb'
  | 'stopper_cb'
  | 'cover_cb'
  | 'progressive_cb'
  | 'aerial_cb'
  // Midfielders
  | 'deep_lying_playmaker'
  | 'controller_midfielder'
  | 'ball_winner'
  | 'box_to_box'
  | 'ball_carrier'
  | 'advanced_playmaker'
  // Fullbacks
  | 'inverted_fullback'
  | 'attacking_fullback'
  | 'defensive_fullback'
  | 'wingback'
  | 'playmaking_fullback'
  // Attackers
  | 'poacher'
  | 'target_9'
  | 'complete_9'
  | 'pressing_forward'
  | 'inside_forward'
  | 'touchline_winger'
  | 'creative_forward';

export interface ArchetypeDefinition {
  id: ArchetypeId;
  name: string;
  primaryPositionCohort: PositionCohort;
  description: string;
  /**
   * Relative weights over Candidate Football Dimensions.
   * Weights sum to 1.0 for each archetype.
   */
  dimensionWeights: Partial<Record<DimensionId, number>>;
}
