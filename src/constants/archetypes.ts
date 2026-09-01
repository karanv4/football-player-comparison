/**
 * Archetype Definitions & Dimension Weight Configurations
 * Targets Premier League 2024/25 Player Profile & Role Vector Engine
 */

import { ArchetypeDefinition, ArchetypeId, PositionCohort } from '../types';

export const ARCHETYPES: Record<ArchetypeId, ArchetypeDefinition> = {
  // ==========================================
  // GOALKEEPERS (4)
  // ==========================================
  shot_stopper: {
    id: 'shot_stopper',
    name: 'Shot Stopper',
    primaryPositionCohort: 'GK',
    description: 'Reflex shot-stopping, post-shot xG overperformance, and close-range reaction saves.',
    dimensionWeights: {
      gk_shot_stopping: 0.60,
      gk_high_claiming: 0.25,
      passing_range: 0.10,
      gk_sweeping: 0.05,
    },
  },
  sweeper_keeper: {
    id: 'sweeper_keeper',
    name: 'Sweeper Keeper',
    primaryPositionCohort: 'GK',
    description: 'Proactive coverage behind a high defensive line, defensive actions outside penalty area, and deep sweeping.',
    dimensionWeights: {
      gk_sweeping: 0.45,
      gk_shot_stopping: 0.25,
      passing_range: 0.15,
      gk_high_claiming: 0.15,
    },
  },
  distributor_gk: {
    id: 'distributor_gk',
    name: 'Distributor Keeper',
    primaryPositionCohort: 'GK',
    description: 'Deep build-up hub, accurate passing across distances, diagonal switches, and acting as an 11th outfield player.',
    dimensionWeights: {
      passing_range: 0.40,
      gk_shot_stopping: 0.25,
      buildup_involvement: 0.20,
      gk_sweeping: 0.15,
    },
  },
  traditional_keeper: {
    id: 'traditional_keeper',
    name: 'Traditional Keeper',
    primaryPositionCohort: 'GK',
    description: 'Line-holding focus, penalty box command, basic clearances, and low-risk distribution.',
    dimensionWeights: {
      gk_shot_stopping: 0.50,
      gk_high_claiming: 0.35,
      passing_range: 0.15,
    },
  },

  // ==========================================
  // CENTER BACKS (5)
  // ==========================================
  ball_playing_cb: {
    id: 'ball_playing_cb',
    name: 'Ball-Playing Defender',
    primaryPositionCohort: 'CB',
    description: 'Deep build-up initiation, line-breaking progressive passes, passing range, and composed circulation.',
    dimensionWeights: {
      progressive_passing: 0.35,
      passing_range: 0.25,
      buildup_involvement: 0.15,
      ball_winning: 0.15,
      aerial_dominance: 0.10,
    },
  },
  stopper_cb: {
    id: 'stopper_cb',
    name: 'Front-Foot Stopper',
    primaryPositionCohort: 'CB',
    description: 'Aggressive physical defending, stepping out of the backline to engage attackers, and ground/aerial duels.',
    dimensionWeights: {
      ball_winning: 0.35,
      defensive_activity: 0.25,
      aerial_dominance: 0.25,
      high_pressing: 0.10,
      ball_retention: 0.05,
    },
  },
  cover_cb: {
    id: 'cover_cb',
    name: 'Cover / Sweeper CB',
    primaryPositionCohort: 'CB',
    description: 'Positionally disciplined sweeper, tracking channel runs, last-man recoveries, clearances, and safe recycling.',
    dimensionWeights: {
      defensive_activity: 0.35,
      ball_retention: 0.20,
      ball_winning: 0.20,
      aerial_dominance: 0.15,
      passing_range: 0.10,
    },
  },
  progressive_cb: {
    id: 'progressive_cb',
    name: 'Progressive / Carrying CB',
    primaryPositionCohort: 'CB',
    description: 'Drives forward into midfield with the ball at feet, progressive carry yardage, and committing opposition midfielders.',
    dimensionWeights: {
      progressive_carrying: 0.35,
      progressive_passing: 0.25,
      dribbling_1v1: 0.15,
      ball_winning: 0.15,
      aerial_dominance: 0.10,
    },
  },
  aerial_cb: {
    id: 'aerial_cb',
    name: 'Aerial-Dominant CB',
    primaryPositionCohort: 'CB',
    description: 'Airspace dominance in open play and set-pieces, high aerial duel win rate, and penalty box clearances.',
    dimensionWeights: {
      aerial_dominance: 0.50,
      defensive_activity: 0.25,
      ball_winning: 0.15,
      passing_range: 0.10,
    },
  },

  // ==========================================
  // DEFENSIVE & CENTRAL MIDFIELDERS (6)
  // ==========================================
  deep_lying_playmaker: {
    id: 'deep_lying_playmaker',
    name: 'Deep-Lying Playmaker (Regista)',
    primaryPositionCohort: 'DM',
    description: 'Dictates tempo from deep positions with high passing range, progressive switches, and vertical distribution.',
    dimensionWeights: {
      progressive_passing: 0.35,
      passing_range: 0.25,
      directness_risk: 0.15,
      buildup_involvement: 0.15,
      ball_retention: 0.10,
    },
  },
  controller_midfielder: {
    id: 'controller_midfielder',
    name: 'Controller / Metronome',
    primaryPositionCohort: 'CM',
    description: 'High-volume possession anchor with elite pass completion, low turnovers, and continuous ball recycling.',
    dimensionWeights: {
      tempo_control: 0.35,
      ball_retention: 0.30,
      buildup_involvement: 0.20,
      passing_range: 0.15,
    },
  },
  ball_winner: {
    id: 'ball_winner',
    name: 'Ball Winner / Destroyer',
    primaryPositionCohort: 'DM',
    description: 'Disrupts opposition attacks with ground tackles, pAdj interceptions, transition stops, and physical authority.',
    dimensionWeights: {
      ball_winning: 0.40,
      defensive_activity: 0.35,
      aerial_dominance: 0.15,
      ball_retention: 0.10,
    },
  },
  box_to_box: {
    id: 'box_to_box',
    name: 'Box-to-Box Midfielder (Engine)',
    primaryPositionCohort: 'CM',
    description: 'High physical and spatial coverage across all thirds: transition recoveries, carries, forward passing, and late box arrivals.',
    dimensionWeights: {
      defensive_activity: 0.25,
      progressive_carrying: 0.20,
      box_penetration: 0.20,
      progressive_passing: 0.20,
      ball_winning: 0.15,
    },
  },
  ball_carrier: {
    id: 'ball_carrier',
    name: 'Transition Ball Carrier',
    primaryPositionCohort: 'CM',
    description: 'Drives transitions through athletic ball carrying, progressive carry distance, and take-ons in the middle third.',
    dimensionWeights: {
      progressive_carrying: 0.40,
      dribbling_1v1: 0.25,
      ball_retention: 0.15,
      progressive_passing: 0.10,
      ball_winning: 0.10,
    },
  },
  advanced_playmaker: {
    id: 'advanced_playmaker',
    name: 'Advanced Playmaker',
    primaryPositionCohort: 'AM',
    description: 'Operates between lines in the final third to create chances via key passes, through balls, and shot-creating actions.',
    dimensionWeights: {
      chance_creation: 0.35,
      progressive_passing: 0.25,
      directness_risk: 0.15,
      dribbling_1v1: 0.15,
      shot_generation: 0.10,
    },
  },

  // ==========================================
  // FULLBACKS & WINGBACKS (5)
  // ==========================================
  inverted_fullback: {
    id: 'inverted_fullback',
    name: 'Inverted Fullback',
    primaryPositionCohort: 'FB/WB',
    description: 'Tucks inside during build-up to form a central double-pivot; high central passing touches, safe circulation, and rest defense.',
    dimensionWeights: {
      buildup_involvement: 0.30,
      passing_range: 0.25,
      ball_retention: 0.20,
      progressive_passing: 0.15,
      defensive_activity: 0.10,
    },
  },
  attacking_fullback: {
    id: 'attacking_fullback',
    name: 'Attacking / Overlapping Fullback',
    primaryPositionCohort: 'FB/WB',
    description: 'High-energy wide runner who overlaps to deliver crosses, cutbacks, progressive carries, and attacking box entries.',
    dimensionWeights: {
      progressive_carrying: 0.30,
      box_penetration: 0.25,
      chance_creation: 0.20,
      dribbling_1v1: 0.15,
      defensive_activity: 0.10,
    },
  },
  defensive_fullback: {
    id: 'defensive_fullback',
    name: 'Defensive Fullback (Lockdown)',
    primaryPositionCohort: 'FB/WB',
    description: 'Prioritizes backline structure, 1v1 ground duel containment against wingers, and defensive clearances.',
    dimensionWeights: {
      ball_winning: 0.35,
      defensive_activity: 0.30,
      aerial_dominance: 0.20,
      ball_retention: 0.15,
    },
  },
  wingback: {
    id: 'wingback',
    name: 'Dynamic Wingback',
    primaryPositionCohort: 'FB/WB',
    description: 'End-to-end flank operator providing width in both transition defense and attacking phases with high progressive carrying.',
    dimensionWeights: {
      progressive_carrying: 0.30,
      defensive_activity: 0.25,
      box_penetration: 0.20,
      chance_creation: 0.15,
      ball_winning: 0.10,
    },
  },
  playmaking_fullback: {
    id: 'playmaking_fullback',
    name: 'Playmaking Fullback',
    primaryPositionCohort: 'FB/WB',
    description: 'Primary creative hub from wide areas; high progressive pass volume, deep diagonal switches, through balls, and crosses.',
    dimensionWeights: {
      chance_creation: 0.30,
      progressive_passing: 0.30,
      directness_risk: 0.20,
      passing_range: 0.10,
      defensive_activity: 0.10,
    },
  },

  // ==========================================
  // ATTACKERS & WINGERS (7)
  // ==========================================
  poacher: {
    id: 'poacher',
    name: 'Pure Poacher',
    primaryPositionCohort: 'ST/CF',
    description: 'Pure penalty-box finisher characterized by high box touches, close-range shot generation, and clinical execution.',
    dimensionWeights: {
      box_penetration: 0.40,
      shot_generation: 0.35,
      finishing: 0.25,
    },
  },
  target_9: {
    id: 'target_9',
    name: 'Target Forward',
    primaryPositionCohort: 'ST/CF',
    description: 'Physical focal point; dominates aerial duels, holds up play, box presence, and provides lay-offs for runners.',
    dimensionWeights: {
      aerial_dominance: 0.40,
      box_penetration: 0.25,
      shot_generation: 0.15,
      finishing: 0.10,
      chance_creation: 0.10,
    },
  },
  complete_9: {
    id: 'complete_9',
    name: 'Complete Forward',
    primaryPositionCohort: 'ST/CF',
    description: 'All-round attacking profile combining box finishing, shot generation, link-up creation, channel running, and pressing.',
    dimensionWeights: {
      finishing: 0.20,
      box_penetration: 0.20,
      chance_creation: 0.20,
      progressive_carrying: 0.15,
      shot_generation: 0.15,
      high_pressing: 0.10,
    },
  },
  pressing_forward: {
    id: 'pressing_forward',
    name: 'Defensive / Pressing Forward',
    primaryPositionCohort: 'ST/CF',
    description: 'First line of defense; characterized by high tackles in attacking third and forcing turnovers high up the pitch.',
    dimensionWeights: {
      high_pressing: 0.40,
      defensive_activity: 0.25,
      shot_generation: 0.15,
      box_penetration: 0.10,
      finishing: 0.10,
    },
  },
  inside_forward: {
    id: 'inside_forward',
    name: 'Inside Forward',
    primaryPositionCohort: 'Winger',
    description: 'Starts wide and cuts inside onto stronger foot into half-spaces to generate direct shots on goal.',
    dimensionWeights: {
      shot_generation: 0.30,
      box_penetration: 0.25,
      finishing: 0.20,
      dribbling_1v1: 0.15,
      chance_creation: 0.10,
    },
  },
  touchline_winger: {
    id: 'touchline_winger',
    name: 'Touchline / 1v1 Winger',
    primaryPositionCohort: 'Winger',
    description: 'Stays wide to isolate fullbacks, driving down the flank with high 1v1 take-on volume and wide deliveries.',
    dimensionWeights: {
      dribbling_1v1: 0.35,
      progressive_carrying: 0.25,
      chance_creation: 0.25,
      box_penetration: 0.15,
    },
  },
  creative_forward: {
    id: 'creative_forward',
    name: 'Creative Forward / Wide Playmaker',
    primaryPositionCohort: 'Winger',
    description: 'Operates from wide or withdrawn pockets to unlock defenses via through balls, cutbacks, and creative passing.',
    dimensionWeights: {
      chance_creation: 0.35,
      progressive_passing: 0.25,
      directness_risk: 0.15,
      dribbling_1v1: 0.15,
      shot_generation: 0.10,
    },
  },
};

/**
 * Helper to get all archetypes associated with a primary position cohort.
 */
export function getArchetypesForCohort(cohort: PositionCohort): ArchetypeDefinition[] {
  return Object.values(ARCHETYPES).filter(
    (archetype) => archetype.primaryPositionCohort === cohort
  );
}

/**
 * List of all 27 Archetype IDs.
 */
export const ARCHETYPE_IDS = Object.keys(ARCHETYPES) as ArchetypeId[];
