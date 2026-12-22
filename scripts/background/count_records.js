(function () {
    var TABLE_NAME = 'incident';
    var aggregate = new GlideAggregate(TABLE_NAME);

    aggregate.addAggregate('COUNT');
    aggregate.query();

    if (aggregate.next()) {
        gs.info('Record count for ' + TABLE_NAME + ': ' + aggregate.getAggregate('COUNT'));
    } else {
        gs.info('No aggregate result returned for table ' + TABLE_NAME + '.');
    }
})();
