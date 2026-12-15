"""Write the alignment files for the Roman Catechism, Part I, Articles II-XII.

Each row: (id, heading, [paragraph numbers], [declarations], note, gap).
Declarations use short prefixes: C. = baseline Catechism (rev51), T. = baseline
Tertia Pars, S. = baseline Supplement, R. = rebuilt Prima Pars (rev55),
RG. = rebuilt Grounding, RS. = rebuilt Summa (ReceptaclesAfterDeath).
Chosen by the AI from names, docstrings and citations; needs human review.
"""
import json, sys
from pathlib import Path

P = {"C.": "ScholasticOntology.Catechism.", "T.": "ScholasticOntology.Summa.TertiaPars.",
     "S.": "ScholasticOntology.Summa.Supplementum.", "R.": "ScholasticOntology.Rebuilt.Summa.PrimaPars.",
     "RG.": "ScholasticOntology.Rebuilt.Grounding.", "RS.": "ScholasticOntology.Rebuilt.Summa.", "G.": "ScholasticOntology.Grounding."}
def full(n):
    for k in sorted(P, key=len, reverse=True):
        if n.startswith(k):
            return P[k] + n[len(k):]
    return n

NOTICE = ("EXPERIMENTAL – AI generated, provided as-is, no warranty. DRAFT – NOT REVIEWED. Alignment of source "
          "passages to Lean declarations, chosen by the AI (Claude Opus 5.5) from the names, docstrings "
          "and citations in the code; in need of human review. Specified by:  Institute for "
          "Computational Theology. Copyright © 2026 Institute for Computational Theology. "
          "SPDX-License-Identifier: Apache-2.0. Distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND.")
CODE = ("the Catechism modules of the baseline, code rev51 (the rewrite reaches the Catechism in phase 7), "
        "with the Summa modules (baseline Tertia Pars and Supplement, rebuilt Prima Pars, code rev55) "
        "where they formalize the same teaching")
SOURCE = "The Catechism of the Council of Trent, translated by J. Donovan (New York, Catholic Publication Society), public domain"
NOPARA = "Not formalized: exhortation and pastoral application."

ART = {
 2: ('"And in Jesus Christ, his only Son, our Lord"', [
  ("intro", "The blessings of this article; the fall and the promise of a Saviour", ["intro"],
   ["C.theIncarnationWasNecessaryForRestoringMan", "C.theIncarnationWasNotAbsolutelyNecessary",
    "C.onlyTheWordIncarnateSatisfiesCondignly", "T.christsDescentFromAdam"],
   "The promise and the types of the Old Testament are not modelled; the code states why a Redeemer was needed and who alone could satisfy.", ""),
  ("jesus", '"Jesus": the name of Saviour', ["jesus"], [], "", "The meaning of the name and its Old Testament bearers are not formalized."),
  ("christ", '"Christ": prophet, priest and king', ["christ"], ["T.christIsThePriestOfTheNewLaw", "T.theSonIsTheOneMediator"],
   "", "The three offices of prophet and king are not formalized; only the priesthood and mediation are."),
  ("only-son", '"His only Son": eternal generation and one Person in two natures', ["only-son"],
   ["C.Incarnation.christIsGod", "C.TrinityInTheCreed.sonIsBegottenByTheFather",
    "C.TrinityInTheCreed.onlyTheSonIsBegottenAndOnlyByTheFather", "C.Incarnation.christIsOnePerson",
    "C.Incarnation.theSonHasBothNatures", "T.twoNativitiesOfOnePerson", "C.godIsManButTheDivinityIsNotTheHumanity"], "", ""),
  ("our-lord", '"Our Lord"', ["our-lord"], ["C.thisManIsTheCreator", "T.christIsHeadOfAllMenInDegrees"],
   "Lordship as God is read through the communication of idioms (this man is the creator); lordship as man through Christ's headship.", ""),
  ("exhortation", "Exhortation", ["exhortation"], [], "", NOPARA)]),
 3: ('"Who was conceived of the Holy Ghost, born of the Virgin Mary"', [
  ("conceived", '"Conceived of the Holy Ghost": the Word made flesh', [1, 2],
   ["C.Incarnation.theSonAssumedAHumanNature", "C.Incarnation.onlyTheSonAssumedIt", "C.Incarnation.theFatherDidNotBecomeMan",
    "C.Incarnation.theHolyGhostDidNotBecomeMan", "C.Incarnation.christIsOnePerson", "C.Incarnation.theTwoNaturesAreDistinct",
    "C.Incarnation.theHumanNatureRemainsCreated", "C.MarianDoctrines.virginalConception"],
   "The rule that the works of God outside Himself are common to the three Persons is used, not stated, here: the Incarnation is the Son's alone as to the term (onlyTheSonAssumedIt).", ""),
  ("appropriated", "Why the Incarnation is attributed to the Holy Ghost", [3], ["C.Incarnation.theHolyGhostIsNotTheFatherOfChrist"],
   "Appropriation itself is not a defined notion in the Catechism modules.", ""),
  ("instant", "In one instant: body formed, soul created, Godhead united; Mother of God; fulness of grace", [4],
   ["T.christWasAnimatedInTheFirstInstant", "T.christWasPerfectFromTheFirstInstant", "C.maryIsTheMotherOfGod", "T.theGraceOfTheHeadIsHabitualGrace"], "", ""),
  ("adoption", "Christ is not an adopted son", [5], ["T.christAsManIsNotAnAdoptedSon"], "", ""),
  ("fruit-conception", "Fruit of the mystery of the conception", [6], [], "", NOPARA),
  ("born", '"Born of the Virgin Mary": virginity in the birth; the second Eve', [7, 8],
   ["C.MarianDoctrines.perpetualVirginity", "T.theThreeMomentsOfVirginity", "C.maryIsTheMotherOfGod", "T.twoNativitiesOfOnePerson"],
   "", "The comparisons Christ/Adam and Mary/Eve are not formalized."),
  ("types", "Types and prophecies; lessons of the Nativity", [9, 10, 11, 12], [], "", "Figures of the Old Testament and the moral lessons of the Nativity are not formalized.")]),
 4: ('"Suffered under Pontius Pilate, was crucified, dead, and buried"', [
  ("suffered", '"Suffered under Pontius Pilate, was crucified": the historical fact and the suffering soul', [1, 2, 3],
   ["C.HistoricalClaimsOfTheCreed.sufferedUnderPontiusPilate", "C.HistoricalClaimsOfTheCreed.wasCrucified",
    "T.theSoulOfChristInThePassion", "T.sufferingAndVisionAtOnce", "C.godSuffered", "C.theDivinityDidNotSuffer", "C.Incarnation.theFatherDidNotSuffer"],
   "The historical claims are primitive propositions with an empirical tag (design decision D-04), so evidence can be flagged without touching the grades.", ""),
  ("cross", "Why the death of the cross; figures and prophecies", [4], ["T.thePassionWasNotAbsolutelyNecessary", "T.thePassionWasNecessaryAs"],
   "", "The congruity of the cross in particular and the Old Testament figures are not formalized."),
  ("dead", '"Dead": the soul separated, the Godhead united to both', [5], ["C.HistoricalClaimsOfTheCreed.diedAndWasBuried", "T.theUnionInTheDeathOfChrist", "C.godDied"], "", ""),
  ("voluntary", "He died freely", [6, 7], ["T.theCausesOfThePassion"], "", "That Christ's death was voluntary is read only through the causes of the Passion."),
  ("buried", '"Buried": God was buried; the body saw no corruption', [8, 9], ["T.theBodyOfChristSawNoCorruption", "C.godDied", "T.christInTheThreeDays"], "", ""),
  ("who", "Who suffers, and why: the sins of all; the authors of the Passion; delivered by the Father", [10, 11, 12, 13],
   ["C.Incarnation.theSonSatisfiesCondignly", "C.onlyTheWordIncarnateSatisfiesCondignly", "C.aMereCreatureCannotSatisfyCondignly",
    "C.UniversalRedemption.christDiedForAll", "T.theCausesOfThePassion"], "", ""),
  ("bitterness", "The bitterness of the Passion", [14, 15], ["T.theSoulOfChristInThePassion", "T.theDefectsChristAssumed"], "", ""),
  ("fruits", "The fruits of the Passion: deliverance, satisfaction, sacrifice, example", [16, 17, 18],
   ["T.thePassionWorkedInFiveWays", "T.theEffectsOfThePassionAreApplied", "C.UniversalRedemption.christDiedForEachAndTheBenefitRequiresRebirth",
    "C.Incarnation.theSonHasBothRequirementsOfCondignSatisfaction"], "", ""),
  ("conclusion", "Conclusion", [19], [], "", NOPARA)]),
 5: ('"He descended into hell, the third day he arose again from the dead"', [
  ("descended", '"He descended into hell": the soul in limbo, the body in the tomb, the Godhead with both', [1, 2],
   ["C.christsSoulWentInEssenceTo", "C.inEssenceToOnePlaceByEffectToAll", "T.christInTheThreeDays", "T.theUnionInTheDeathOfChrist"], "", ""),
  ("hell", 'The meaning of "hell": three abodes', [3, 4],
   ["C.StateAfterDeath.nextStates", "C.purgatoryEndsInHeaven", "C.noOnePassesFromHell", "RS.everyPassingLeadsToHeaven", "RS.noOnePassesOutOfHeavenOrHell"],
   "The Catechism names three abodes (hell of the damned, purgatory, bosom of Abraham); the rebuilt Summa keeps St. Thomas's five receptacles. See tensions T-98 and T-101 in the code.", ""),
  ("why-descended", "Why Christ descended: to free the just and to show His power", [5, 6, 7],
   ["C.theDescentDeliveredOnlyTheHolyFathers", "C.effectOfTheDescent", "C.whereTheSoulWentInEssenceItDelivered", "C.theDescentAgreesWithFinality", "T.theDescentAgreesWithRev27"], "", ""),
  ("rose", '"He arose again": by His own power, the first to rise to immortal life', [8, 9],
   ["C.HistoricalClaimsOfTheCreed.roseOnTheThirdDay", "T.christRoseByHisOwnPowerAsGodAndWasRaisedByTheFatherAsMan",
    "T.christIsTheFirstToRiseToImmortalLife", "T.theResurrectionOfChrist"], "", ""),
  ("third-day", '"The third day"; "according to the Scriptures"', [10, 11],
   ["T.theThirdDayWasFitting", "C.HistoricalClaimsOfTheCreed.theTombWasEmpty", "C.HistoricalClaimsOfTheCreed.withoutTheResurrectionThePaschalMysteryFails"],
   "St. Paul's conditional (1 Cor 15:14-17), quoted here, is stated as logic in the code.", ""),
  ("necessity", "Why He had to rise", [12, 13], ["T.theExaltationOfChrist"], "", "The reasons of fittingness (justice of God, our faith and hope) are not formalized one by one."),
  ("advantages", "What the Resurrection gives us: efficient cause and model of our rising", [14, 15, 16, 17],
   ["T.theCausalityOfTheResurrection", "C.ResurrectionOfTheDead.theFirstfruitsHaveRisen"], "", "")]),
 6: ('"He ascended into heaven, sitteth at the right hand of God the Father Almighty"', [
  ("ascended", '"He ascended into heaven": as man, by His own power', [1, 2, 3], ["T.theExaltationOfChrist"],
   "", "The Ascension has no declaration of its own in the Catechism modules; the baseline Tertia Pars has the exaltation of Christ only."),
  ("right-hand", '"Sitteth at the right hand": a figure for royal power and glory', [4], ["T.theExaltationOfChrist"], "", "The figurative reading of \"right hand\" is not formalized."),
  ("why", "Why He ascended: His kingdom, our advocate, the sending of the Holy Ghost", [5, 6, 7], ["T.theSonIsTheOneMediator"], "", "Not formalized beyond Christ as the one mediator."),
  ("advantages", "Advantages of the Ascension: faith, hope, love; the Church", [8, 9, 10, 11], [], "", NOPARA)]),
 7: ('"From thence he shall come to judge the living and the dead"', [
  ("judge", "Christ the Judge; His two comings", [1], ["S.factsOfTheGeneralJudgement", "S.FactsOfTheGeneralJudgement.christJudgesInHisHumanForm"], "", ""),
  ("two-judgements", "The particular and the general judgement; why a general judgement", [2, 3, 4, 5],
   ["C.StateAtDeath.destination", "S.FactsOfTheGeneralJudgement.everyDeedIsManifested", "C.afterTheJudgementOnlyEternalStatesRemain", "S.theJudgementAgreesWithRev27"],
   "The signs before the judgement (preaching of the Gospel, apostasy, Antichrist) are not formalized.", ""),
  ("sentence", "The sentence: the pain of loss and the pain of sense, eternal", [6, 7],
   ["C.actualMortalSinLeadsToEternalPunishment", "C.StateAtDeath.punishment", "S.factsOfThePunishmentOfTheDamned", "C.noOnePassesFromHell", "C.moreMeritMoreGlory"], "", ""),
  ("fruit", "Fruit of this article", [8], [], "", NOPARA)]),
 8: ('"I believe in the Holy Ghost"', [
  ("intro", "Why this article must be taught carefully", [1], [], "", NOPARA),
  ("name", 'The name "Holy Ghost"; why the third Person has no proper name', [2, 3], ["R.HolyTrinity.holyGhost", "R.onlyTheHolyGhostProceeds"] if False else ["R.HolyTrinity.holyGhost", "R.HolyTrinity.onlyTheHolyGhostProceeds"],
   "St. Thomas gives the Holy Ghost the proper names Love and Gift (ST I, qq. 37-38); the Catechism says the procession has no proper name. Not modelled as a difference.", ""),
  ("god", "The Holy Ghost is God, equal to the Father and the Son", [4, 5, 6, 7, 8], ["C.TrinityInTheCreed.everyPersonIsGod", "R.fatherSonAndHolyGhostAreEachGod", "C.TrinityInTheCreed.thePersonsAreOneGod"], "", ""),
  ("third-person", "The third Person, distinct; Lord and giver of life (Constantinople I)", [9, 10],
   ["C.TrinityInTheCreed.fatherIsNotTheHolyGhost", "C.TrinityInTheCreed.sonIsNotTheHolyGhost", "C.TrinityInTheCreed.holyGhostProceedsFromTheFather"], "", ""),
  ("procession", '"Who proceedeth from the Father and the Son", as from one principle', [11],
   ["C.TrinityInTheCreed.holyGhostProceedsFromTheSon", "R.holyGhostProceedsFromTheSon", "R.activeSpirationIsCommonToFatherAndSon", "RG.passiveSpirationIsTheHolyGhostsAlone"],
   "The Filioque sits in the Catechism's Trinity class (decision D-35).", ""),
  ("gifts", "The works attributed to the Holy Ghost; He is called Gift; the seven gifts", [12, 13, 14], ["R.RecordedMission", "R.theRecordedMissionsAreOfProceedingPersons"],
   "", "Appropriation and the seven gifts are not formalized in the Catechism modules."),
  ("justification", "The grace of justification, His highest gift", [15], ["C.justificationIsNotOnlyRemission", "C.theFormalCauseIsOneAndInherent"], "", "")]),
 9: ('"I believe the Holy Catholic Church"', [
  ("why", "Why this article must be taught: heresy", [1], [], "", "The definition of a heretic (pertinacity against the Church's authority) is not formalized here."),
  ("name", 'The word "Church" and its figures', [2, 3, 4], [], "", "The meaning of the name and the figures (house, flock, spouse, body) are not formalized."),
  ("parts", "Church triumphant and militant; the good and the bad; who are outside", [5, 6, 7],
   ["C.StateOfTheChurch.stateAfterDeath", "C.TheChurch.IsMember", "C.TheChurch.aSinnerWhoKeepsTheFaithRemainsAMember"],
   "The Catechism names two parts (triumphant, militant); the code also has the Church suffering, as later in the same Catechism and at Florence.", ""),
  ("one", "The first mark: unity; the visible head", [8, 9, 10], ["C.TheChurch.theChurchHasEveryMark", "C.MarkOfTheChurch.fourMarksEachAMotiveOfCredibility"],
   "", "The primacy of Peter's successor is not a declaration of the Catechism modules."),
  ("holy-catholic", "The marks of holiness and catholicity", [11, 12], ["C.TheChurch.theChurchHasEveryMark", "C.TheChurch.everyoneSavedIsAMemberOrUnitedByDesire", "C.TheChurch.noSalvationOutsideTheChurch"], "", ""),
  ("apostolic", "The mark of apostolicity; she cannot err in faith or morals; figures", [13, 14, 15],
   ["C.MarkOfTheChurch.isAMotiveOfCredibility", "C.DefiningAct.isIrreformable"], "The code states infallibility for definitions (Vatican I), later than the Catechism.", ""),
  ("article-of-faith", 'How the Church is an article of faith; "believe the Church", not "in"', [16, 17], [], "", "Not formalized."),
  ("communion", '"The communion of saints": the sacraments, prayer, members of one body', [18, 19, 20, 21, 22],
   ["C.canPrayFor", "C.suffragesAndIntercessionUnderEveryOpinion", "C.noOnePraysForTheBlessed", "C.theSettledCasesAgreeUnderBothOpinions"], "", "")]),
 10: ('"The forgiveness of sins"', [
  ("power", "The Church has the power of forgiving sins", [1], ["C.SinnerSeekingForgiveness.theChurchCanForgiveEverySinInThisLife"], "", ""),
  ("baptism-penance", "Baptism forgives all; the keys for sins after Baptism; any sin, any time", [2, 3],
   ["C.SinnerSeekingForgiveness.isForgiven", "C.recoveryIsByPenanceNotBySecondBaptism", "C.penanceIsTheSecondPlank", "C.SinnerSeekingForgiveness.theSinAgainstTheHolyGhostIsForgivenWhenRepented"], "", ""),
  ("ministers", "Only bishops and priests; only through the sacraments", [4], ["C.PenanceAsCelebrated.onlyAPriestAbsolves", "C.SinnerSeekingForgiveness.noForgivenessWithoutSorrow"], "", ""),
  ("dignity", "The greatness of this power: God alone forgives; given to Christ as man, then to His ministers", [5, 6, 7], [], "", "The argument from the power of God is not formalized."),
  ("use", "Use it, and do not presume on it", [8, 9, 10], ["C.everyMortalSinLosesCharity", "C.theFallenRiseAgainByPenanceNotByFaithAlone", "C.SinnerSeekingForgiveness.noForgivenessAfterThisLife"], "", "")]),
 11: ('"The resurrection of the body"', [
  ("why-body", 'Why "of the body": the soul is immortal', [1, 2], ["G.ResurrectionReadInTheMetaphysics.theSameSoulInformsTheRisen"], "", ""),
  ("proofs", "Proofs from Scripture, analogy and reason", [3, 4, 5, 6], ["C.ResurrectionOfTheDead.paulsArgument", "G.ResurrectionReadInTheMetaphysics.theRisenIsAMan"],
   "The argument that the soul's separation is against nature is read in the metaphysics (the risen is a man because the same soul informs a body).", ""),
  ("all", "All shall rise; all shall die first", [7, 8, 9], ["C.ResurrectionOfTheDead.allWillRise"], "Whether those alive at the end die first is given as the more probable opinion; not formalized.", ""),
  ("same-body", "The same body, whole and perfect", [10, 11, 12, 13, 14],
   ["C.ResurrectionOfTheDead.eachRisesWithHisOwnBody", "C.ResurrectionOfTheDead.everyoneRisesWithTheBodyHeNowBears", "S.theResurrectionAgreesWithRev27"], "", ""),
  ("immortal", "Immortality for all", [15], ["C.risenBodyIsImmortal"], "", ""),
  ("gifts", "The four gifts of the glorious body", [16, 17, 18, 19],
   ["C.GiftOfTheGloriousBody", "C.giftsOfTheRisenBody", "C.theBlessedHaveTheFourGiftsAndTheDamnedNone", "S.giftsAsInTheSupplement", "T.theClarityOfTheTransfiguration"],
   "The Catechism makes brightness unequal among the saints; the code records the four gifts but not their degrees.", ""),
  ("fruit", "Fruit of this article", [20, 21, 22], [], "", NOPARA)]),
 12: ('"Life everlasting"', [
  ("meaning", '"Life everlasting": everlasting happiness, not mere continuance', [1, 2, 3], ["C.StateAfterDeath.isEternal"], "", ""),
  ("not-lost", "Happiness once attained is never lost", [4, 5], ["R.noSequenceOfActsTakesTheBlessedOutOfBeatitude", "C.afterTheJudgementOnlyEternalStatesRemain"], "", ""),
  ("no-evil", "Freedom from every evil, enjoyment of every good", [6, 7], ["C.everyoneWhoDiesInGraceReachesHeaven"], "", ""),
  ("essential", "Essential happiness: the vision of God, by the light of glory", [8, 9, 10],
   ["S.factsOfTheBeatificVision", "S.FactsOfTheBeatificVision.needTheLightOfGlory", "R.noCreatedIntellectComprehendsSubsistentExistence",
    "RG.noCreatedIntellectComprehendsTheGodhead", "C.everyoneWhoDiesInGraceHasGlory"], "", ""),
  ("accessory", "Accessory goods: glory, honour, peace; many mansions", [11, 12, 13], ["C.degreeOfGlory", "C.moreMeritMoreGlory"], "", ""),
  ("means", "How to attain it", [14], ["C.onlyCharityRemainsInGlory"], "", NOPARA)]),
}

def main(out_dir):
    out = Path(out_dir)
    roman = {2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII"}
    for n, (title, rows) in ART.items():
        segs = []
        for sid, heading, paras, decls, note, gap in rows:
            cat = [f"I.{n:02d}.{p}" if isinstance(p, str) else f"I.{n:02d}.p{p:02d}" for p in paras]
            segs.append({"id": sid, "locus": f"Roman Catechism, Part I, Art. {roman[n]}", "heading": heading,
                         "src": [{"cat": cat}], "decls": [full(d) for d in decls], "note": note, "gap": gap})
        a = {"_notice": NOTICE, "id": f"RomanCatechism_PartI_Art{n:02d}",
             "title": f"Catechism of the Council of Trent, Part I, Article {roman[n]}: {title}",
             "codeLabel": CODE, "sourceLabel": SOURCE, "sourceNote": "", "onlineText": "https://archive.org/details/cu31924029395799",
             "modules": [], "segments": segs}
        (out / f"RomanCatechism_PartI_Art{n:02d}.json").write_text(json.dumps(a, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(ART), "alignments written")

if __name__ == "__main__":
    main(sys.argv[1])
