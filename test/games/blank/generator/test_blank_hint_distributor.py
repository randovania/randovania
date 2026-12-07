from randovania.games.blank.generator.hint_distributor import BlankHintDistributor


async def test_specific_location_precision_sets_include_owner():
    # Hints assigned here are never resolved by the generator, so include_owner must already be set.
    pairs = await BlankHintDistributor().get_specific_location_precision_pairs()

    assert pairs
    for precision in pairs.values():
        assert precision.include_owner is not None
