// Runs at CloudFront before every request (function "ns-index-rewrite"): each page has one address, https://numericalsolution.com/...
// Every other domain and spelling answers with a permanent redirect to it, so that search engines find no copies.
var SITE = 'numericalsolution.com';

// Pages that have moved. The old files stay in the repository and lead on by themselves where this function does not run.
var MOVED = {
    '/capabilities.html': '/features.html',
    '/community.html': '/',
    '/gpus.html': '/scalability/gpus.html',
    '/programme.html': '/roadmap.html',
    '/studies.html': '/research.html',
    '/studies/frontier-bns/index.html': '/verification/frontier-bns/index.html',
    '/studies/moving-excision/index.html': '/research/moving-excision/index.html',
    '/studies/neutron-star-merger/index.html': '/verification/neutron-star-merger/index.html',
    '/studies/orbiting-binary/index.html': '/verification/orbiting-binary/index.html',
    '/studies/orbiting-binary/progress.html': '/verification/orbiting-binary/progress.html',
    '/studies/orbiting-binary/results.html': '/verification/orbiting-binary/results.html',
    '/studies/scalar-induced-gw/index.html': '/verification/scalar-induced-gw/index.html',
    '/studies/unstable-star-collapse/index.html': '/verification/unstable-star-collapse/index.html',
    '/studies/unstable-star-collapse/progress.html': '/verification/unstable-star-collapse/progress.html',
    '/studies/unstable-star-collapse/results.html': '/verification/unstable-star-collapse/results.html',
    '/verification/bit-for-bit.html': '/verification/computational-equivalence.html'
};

function handler(event) {
    var request = event.request;
    var uri = request.uri;
    var host = request.headers.host ? request.headers.host.value.toLowerCase() : SITE;

    // proofs of ownership are read on the domain they are for
    if (uri.indexOf('/zohoverify/') === 0 || uri.indexOf('/.well-known/') === 0 || uri.indexOf('/google') === 0) return request;

    var to = uri;
    if (to !== '/' && to.endsWith('/')) to += 'index.html';
    else if (to !== '/' && to.split('/').pop().indexOf('.') === -1) to += '/index.html';
    if (to === '/index.html') to = '/';
    if (Object.prototype.hasOwnProperty.call(MOVED, to)) to = MOVED[to];

    if (host !== SITE || to !== uri) {
        var parts = [];
        for (var k in request.querystring) {
            var q = request.querystring[k];
            var all = q.multiValue ? q.multiValue : [q];
            for (var i = 0; i < all.length; i++) parts.push(all[i].value === '' ? k : k + '=' + all[i].value);
        }
        return {
            statusCode: 301,
            statusDescription: 'Moved Permanently',
            headers: { location: { value: 'https://' + SITE + to + (parts.length ? '?' + parts.join('&') : '') } }
        };
    }
    if (uri === '/') request.uri = '/index.html';
    return request;
}
