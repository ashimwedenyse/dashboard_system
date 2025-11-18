/** @odoo-module **/

import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { memoize } from "@web/core/utils/functions";
import { reactive } from "@odoo/owl";

const salesService = {
    dependencies: [],
    
    start(env) {
        let statistics = reactive({});
        
        const loadStatistics = memoize(async () => {
            const data = await rpc("/dashboard/sales/statistics");
            Object.assign(statistics, data);
            return statistics;
        });

        // Auto-refresh every 10 minutes
        setInterval(async () => {
            loadStatistics.clear();
            await loadStatistics();
        }, 10 * 60 * 1000);

        return {
            loadStatistics,
            get statistics() {
                return statistics;
            }
        };
    }
};

registry.category("services").add("sales.statistics", salesService);