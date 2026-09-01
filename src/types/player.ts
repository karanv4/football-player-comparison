/**
 * Player Data Types & Vector Interfaces
 * Targets Premier League 2024/25 Player Profile & Role Vector Engine
 */

import {
  ArchetypeId,
  DimensionId,
  PositionCohort,
} from './taxonomy';

/**
 * Raw aggregate statistics ingested for a Premier League 2024/25 player.
 */
export interface RawPlayerStats {
  id: string;
  name: string;
  team: string;
  nominalPosition: string;
  positionCohort: PositionCohort;
  age: number;
  minutesPlayed: number;
  matchesPlayed: number;

  // Shooting Stats
  goals: number;
  shotsTotal: number;
  shotsOnTarget: number;
  shotsFromInsideBox: number;
  npxG: number; // Non-penalty expected goals
  avgShotDistance: number;

  // Passing Stats
  passesAttempted: number;
  passesCompleted: number;
  passesAttemptedShort: number;
  passesCompletedShort: number;
  passesAttemptedMedium: number;
  passesCompletedMedium: number;
  passesAttemptedLong: number;
  passesCompletedLong: number;
  keyPasses: number;
  passesIntoFinalThird: number;
  passesIntoPenaltyArea: number;
  crossesIntoPenaltyArea: number;
  progressivePasses: number;

  // Pass Types & Creation
  throughBalls: number;
  switches: number;
  crosses: number;
  shotCreatingActions: number;
  goalCreatingActions: number;
  xAG: number; // Expected assisted goals

  // Defensive Actions
  tacklesTotal: number;
  tacklesWon: number;
  tacklesDef3rd: number;
  tacklesMid3rd: number;
  tacklesAtt3rd: number;
  challengesAttempted: number;
  challengesLost: number; // Dribbled past
  blocks: number;
  interceptions: number;
  clearances: number;
  errorsLeadingToShot: number;

  // Possession & Ball Carrying
  touchesTotal: number;
  touchesDefPen: number;
  touchesDef3rd: number;
  touchesMid3rd: number;
  touchesAtt3rd: number;
  touchesAttPen: number;
  takeOnsAttempted: number;
  takeOnsSucceeded: number;
  carriesTotal: number;
  progressiveCarries: number;
  progressiveCarryDistance: number;
  carriesIntoFinalThird: number;
  carriesIntoPenaltyArea: number;
  miscontrols: number;
  dispossessions: number;
  progressivePassesReceived: number;

  // Physical & Aerial Duels
  aerialDuelsWon: number;
  aerialDuelsLost: number;
  ballRecoveries: number;
  foulsCommitted: number;
  foulsDrawn: number;

  // Goalkeeping (Applicable for GK cohort)
  goalsAgainst?: number;
  shotsOnTargetAgainst?: number;
  saves?: number;
  cleanSheets?: number;
  postShotXG?: number; // PSxG
  psxgNet?: number; // PSxG - Goals Against
  gkPassesAttempted?: number;
  gkPassesLaunched?: number;
  gkAvgPassLength?: number;
  crossesFaced?: number;
  crossesStopped?: number;
  defActionsOutsideBox?: number;
  avgDistanceDefActions?: number;

  // Team Context (for adjustments)
  teamPossessionPct: number;
}

/**
 * Normalized feature metrics (scaled per-90, rates, ratios, pAdj).
 */
export interface NormalizedPlayerFeatures {
  id: string;

  // Scaled per-90 volume metrics
  shotsP90: number;
  npxGP90: number;
  keyPassesP90: number;
  xAGP90: number;
  passesP90: number;
  progressivePassesP90: number;
  passesIntoFinalThirdP90: number;
  passesIntoBoxP90: number;
  throughBallsP90: number;
  scaP90: number;
  takeOnsAttemptedP90: number;
  progressiveCarriesP90: number;
  carriesIntoBoxP90: number;
  touchesP90: number;
  touchesInAttBoxP90: number;
  aerialDuelsP90: number;
  ballRecoveriesP90: number;

  // Possession-adjusted defensive metrics
  tacklesP90Adj: number;
  tacklesAtt3rdP90Adj: number;
  interceptionsP90Adj: number;
  tacklesPlusInterceptionsP90Adj: number;
  clearancesP90Adj: number;

  // Efficiency and rate metrics
  passCompletionPct: number;
  longPassCompletionPct: number;
  takeOnSuccessPct: number;
  tackleWinPct: number;
  aerialDuelWinPct: number;
  shotAccuracyPct: number;
  goalsMinusNpxGPerShot: number;

  // Ratios and share proportions
  longPassSharePct: number;
  progressivePassRatio: number;
  turnoversPerTouch: number;
  defThirdTouchSharePct: number;
  attThirdTouchSharePct: number;

  // GK specific normalized metrics
  psxgNetP90?: number;
  savePct?: number;
  crossesStoppedPct?: number;
  defActionsOutsideBoxP90?: number;
  avgSweepDistance?: number;
  gkLaunchPct?: number;
}

/**
 * Continuous 0–100 dimension scores across candidate football dimensions.
 */
export type DimensionScores = Record<DimensionId, number>;

/**
 * Tripartite decomposition summary.
 */
export interface TripartiteScores {
  styleOverall: number;
  levelOverall: number;
  riskOverall: number;
  styleDimensions: Partial<Record<DimensionId, number>>;
  levelDimensions: Partial<Record<DimensionId, number>>;
  riskDimensions: Partial<Record<DimensionId, number>>;
}

/**
 * Continuous 0–100 Role Affinity Scores across reference archetypes.
 */
export type RoleVector = Record<ArchetypeId, number>;

/**
 * Top archetype affinity ranking item.
 */
export interface ArchetypeAffinityRanking {
  archetypeId: ArchetypeId;
  name: string;
  affinityScore: number;
  description: string;
}

/**
 * Complete consolidated player profile entity.
 */
export interface PlayerProfile {
  id: string;
  name: string;
  team: string;
  nominalPosition: string;
  positionCohort: PositionCohort;
  age: number;
  minutesPlayed: number;
  matchesPlayed: number;

  // Raw and normalized data
  rawStats: RawPlayerStats;
  normalizedFeatures: NormalizedPlayerFeatures;

  // Multidimensional vector representations
  dimensionScores: DimensionScores;
  tripartiteScores: TripartiteScores;
  roleVector: RoleVector;
  primaryArchetypes: ArchetypeAffinityRanking[];
}

/**
 * Similarity match result comparing a target player to another player.
 */
export interface SimilarityResult {
  targetPlayerId: string;
  matchedPlayer: PlayerProfile;
  overallSimilarity: number; // 0 to 100%
  roleSimilarity: number; // Cosine similarity on Role Vector (0 to 100)
  styleSimilarity: number; // Cosine similarity on Style Sub-vector (0 to 100)
  levelDelta: number; // Matched Level - Target Level (-100 to +100)
  riskDelta: number; // Matched Risk - Target Risk (-100 to +100)
  topSharedArchetypes: ArchetypeId[];
}

/**
 * Similarity search options.
 */
export interface SimilarityQueryOptions {
  limit?: number;
  positionFilter?: PositionCohort[];
  minMinutes?: number;
  maxLevelDelta?: number; // Filter for players of comparable quality level
  sameTeamAllowed?: boolean;
}
