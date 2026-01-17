const Keycloak = require('keycloak-connect');
let _keycloak;

const keycloakConfig = {
    clientId: 'myclient',
    serverUrl: 'http://81.180.223.163:5070',
    realm: 'swrealm',
};

function initKeycloak(memoryStore) {
    if (_keycloak) {
        console.warn('Keycloak is already initialized!');
        return _keycloak;
    }
    console.log('Initializing Keycloak...');
    _keycloak = new Keycloak({ store: memoryStore }, keycloakConfig);
    return _keycloak;
}

function getKeycloak() {
    if (!_keycloak) {
        throw new Error('Keycloak has not been initialized. Call init first.');
    }
    return _keycloak;
}

module.exports = {
    initKeycloak,
    getKeycloak,
};
