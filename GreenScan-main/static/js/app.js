/**
 * GreenScan — App Frontend
 * Controla mapa, formulário de denúncia e requisições à API
 */

// Estado da aplicação
const state = {
    map: null,
    currentImage: null,
    currentImageBase64: null,
    latitude: null,
    longitude: null,
    address: '',
    reports: [],
    markers: {},
};

// Configuração
const API_URL = '/api';
const SEVERITY_COLORS = {
    high: '#A32D2D',
    medium: '#BA7517',
    low: '#639922',
    unknown: '#6B7280',
};

// ========== INICIALIZAÇÃO ==========

document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Iniciando GreenScan...');
    
    initMap();
    fetchReports();
    
    // Atualizar reports a cada 60 segundos
    setInterval(fetchReports, 60000);
});

// ========== MAPA ==========

function initMap() {
    const mapContainer = document.getElementById('map');
    
    // Coordenadas padrão (São Paulo, Brasil)
    const defaultLat = -23.5505;
    const defaultLng = -46.6333;
    
    // Criar mapa
    state.map = L.map('map').setView([defaultLat, defaultLng], 13);
    
    // Adicionar tile layer
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors',
        maxZoom: 19,
    }).addTo(state.map);
    
    console.log('✅ Mapa inicializado');
}

function createMarkerIcon(severity) {
    const color = SEVERITY_COLORS[severity] || SEVERITY_COLORS.unknown;
    
    return L.divIcon({
        className: 'custom-marker',
        html: `
            <div style="
                width: 28px; height: 28px;
                background: ${color};
                border: 3px solid white;
                border-radius: 50% 50% 50% 0;
                transform: rotate(-45deg);
                box-shadow: 0 2px 8px rgba(0,0,0,0.3);
                animation: markerFadeIn 0.4s ease-out forwards;
            "></div>
        `,
        iconSize: [28, 28],
        iconAnchor: [14, 28],
    });
}

// ========== FETCHING REPORTS ==========

async function fetchReports() {
    try {
        console.log('📡 Buscando denúncias...');
        
        const response = await fetch(`${API_URL}/reports`);
        const reports = await response.json();
        
        state.reports = Array.isArray(reports) ? reports : [];
        
        console.log(`✅ ${state.reports.length} denúncias encontradas`);
        
        // Atualizar mapa
        updateMap();
        
        // Atualizar contador
        document.getElementById('report-count').textContent = 
            `${state.reports.length} denúncias`;
        
    } catch (error) {
        console.error('❌ Erro ao buscar denúncias:', error);
        document.getElementById('report-count').textContent = '? denúncias';
    }
}

function updateMap() {
    // Remover marcadores antigos
    Object.values(state.markers).forEach(marker => {
        state.map.removeLayer(marker);
    });
    state.markers = {};
    
    // Adicionar novos marcadores
    state.reports.forEach(report => {
        if (!report.latitude || !report.longitude) return;
        
        const marker = L.marker(
            [report.latitude, report.longitude],
            { icon: createMarkerIcon(report.severity) }
        ).addTo(state.map);
        
        // Popup ao clicar
        const popup = `
            <div class="p-2">
                <p class="font-bold">${report.description || 'Descarte'}</p>
                <p class="text-sm text-gray-600">${report.address || 'Sem endereço'}</p>
                <p class="text-sm">
                    <span class="badge px-2 py-1 rounded text-white text-xs"
                          style="background-color: ${SEVERITY_COLORS[report.severity || 'unknown']}">
                        ${(report.severity || 'desconhecida').toUpperCase()}
                    </span>
                </p>
                ${report.image_url ? `<img src="${report.image_url}" class="w-full mt-2 rounded" style="max-height: 200px; object-fit: cover;">` : ''}
            </div>
        `;
        
        marker.bindPopup(popup);
        state.markers[report.id] = marker;
    });
    
    console.log(`🗺️ ${Object.keys(state.markers).length} marcadores exibidos`);
}

// ========== MODAL DE DENÚNCIA ==========

function openReportModal() {
    document.getElementById('report-modal').classList.remove('hidden');
    document.body.style.overflow = 'hidden';
}

function closeReportModal() {
    document.getElementById('report-modal').classList.add('hidden');
    document.body.style.overflow = 'auto';
    clearForm();
}

function clearForm() {
    state.currentImage = null;
    state.currentImageBase64 = null;
    state.latitude = null;
    state.longitude = null;
    state.address = '';
    
    document.getElementById('preview-container').classList.add('hidden');
    document.getElementById('location-display').classList.add('hidden');
    document.getElementById('location-error').classList.add('hidden');
    document.getElementById('status-message').classList.add('hidden');
}

// ========== UPLOAD DE IMAGEM ==========

function handleDragOver(e) {
    e.preventDefault();
    document.getElementById('upload-area').classList.add('drag-over');
}

function handleDragLeave(e) {
    document.getElementById('upload-area').classList.remove('drag-over');
}

function handleDrop(e) {
    e.preventDefault();
    document.getElementById('upload-area').classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleImage(files[0]);
    }
}

function handleImageSelect(e) {
    if (e.target.files.length > 0) {
        handleImage(e.target.files[0]);
    }
}

function handleImage(file) {
    // Validações
    if (!['image/jpeg', 'image/png', 'image/webp'].includes(file.type)) {
        alert('Apenas imagens JPEG, PNG ou WebP são aceitas.');
        return;
    }
    
    if (file.size > 10 * 1024 * 1024) {
        alert('A imagem deve ter no máximo 10MB.');
        return;
    }
    
    state.currentImage = file;
    
    // Preview
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('preview-img').src = e.target.result;
        document.getElementById('preview-container').classList.remove('hidden');
        document.getElementById('upload-area').style.display = 'none';
    };
    reader.readAsDataURL(file);
    
    // Converter para base64
    const baseReader = new FileReader();
    baseReader.onload = (e) => {
        state.currentImageBase64 = e.target.result.split(',')[1];
    };
    baseReader.readAsDataURL(file);
    
    console.log('✅ Imagem selecionada:', file.name);
}

function clearImage() {
    state.currentImage = null;
    state.currentImageBase64 = null;
    document.getElementById('preview-container').classList.add('hidden');
    document.getElementById('upload-area').style.display = 'flex';
    document.getElementById('image-input').value = '';
}

// ========== LOCALIZAÇÃO ==========

async function getGPS() {
    const btn = event.target;
    btn.disabled = true;
    btn.textContent = '📍 Localizando...';
    
    if (!navigator.geolocation) {
        showLocationError('Geolocalização não suportada pelo navegador.');
        btn.disabled = false;
        btn.textContent = '📍 Usar GPS';
        return;
    }
    
    try {
        navigator.geolocation.getCurrentPosition(
            async (position) => {
                state.latitude = position.coords.latitude;
                state.longitude = position.coords.longitude;
                
                console.log(`📍 GPS: ${state.latitude}, ${state.longitude}`);
                
                // Reverse geocoding
                state.address = await reverseGeocode(state.latitude, state.longitude);
                
                showLocationDisplay();
                btn.disabled = false;
                btn.textContent = '📍 GPS Detectado ✓';
            },
            (error) => {
                let message = 'Erro ao obter localização.';
                if (error.code === error.PERMISSION_DENIED) {
                    message = 'Permissão negada. Use "Selecionar no Mapa".';
                }
                showLocationError(message);
                btn.disabled = false;
                btn.textContent = '📍 Usar GPS';
            },
            { enableHighAccuracy: true, timeout: 10000 }
        );
    } catch (error) {
        showLocationError('Erro: ' + error.message);
        btn.disabled = false;
        btn.textContent = '📍 Usar GPS';
    }
}

async function reverseGeocode(lat, lng) {
    try {
        const response = await fetch(
            `https://nominatim.openstreetmap.org/reverse?format=json&lat=${lat}&lon=${lng}&addressdetails=1`,
            { 
                headers: { 'Accept-Language': 'pt-BR' },
                signal: AbortSignal.timeout(8000)
            }
        );
        
        if (!response.ok) throw new Error();
        
        const data = await response.json();
        return data.display_name || `${lat.toFixed(5)}, ${lng.toFixed(5)}`;
    } catch {
        return `${lat.toFixed(5)}, ${lng.toFixed(5)}`;
    }
}

function showLocationDisplay() {
    document.getElementById('location-error').classList.add('hidden');
    document.getElementById('location-text').textContent = state.address;
    document.getElementById('location-display').classList.remove('hidden');
}

function showLocationError(message) {
    document.getElementById('location-display').classList.add('hidden');
    document.getElementById('error-text').textContent = message;
    document.getElementById('location-error').classList.remove('hidden');
    state.latitude = null;
    state.longitude = null;
}

// ========== MAPA MODAL PARA SELEÇÃO ==========

function openMapModal() {
    document.getElementById('map-modal').classList.remove('hidden');
    
    // Inicializar mapa no modal
    setTimeout(() => {
        const modalMap = L.map('location-map').setView([-23.5505, -46.6333], 13);
        
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '© OpenStreetMap',
            maxZoom: 19,
        }).addTo(modalMap);
        
        // Click para selecionar
        modalMap.on('click', async (e) => {
            const { lat, lng } = e.latlng;
            state.latitude = lat;
            state.longitude = lng;
            state.address = await reverseGeocode(lat, lng);
            
            showLocationDisplay();
            closeMapModal();
            
            console.log(`📍 Localização selecionada: ${lat}, ${lng}`);
        });
        
    }, 100);
}

function closeMapModal() {
    document.getElementById('map-modal').classList.add('hidden');
}

// ========== SUBMIT DENÚNCIA ==========

async function submitReport() {
    // Validações
    if (!state.currentImage) {
        alert('Selecione uma imagem.');
        return;
    }
    
    if (state.latitude === null || state.longitude === null) {
        alert('Marque a localização.');
        return;
    }
    
    const btn = document.getElementById('submit-btn');
    btn.disabled = true;
    btn.innerHTML = '<div class="spinner"></div>';
    
    try {
        showStatus('Analisando imagem...', 'analyzing');
        
        const payload = {
            image_file: state.currentImageBase64,
            mime_type: state.currentImage.type,
            latitude: state.latitude,
            longitude: state.longitude,
            address: state.address,
            user_id: null, // Poderia ser do Supabase Auth
        };
        
        const response = await fetch(`${API_URL}/reports`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload),
        });
        
        const data = await response.json();
        
        if (data.accepted) {
            showStatus('✅ Denúncia registrada com sucesso!', 'success');
            console.log('✅ Denúncia criada:', data.report);
            
            // Aguardar e recarregar
            setTimeout(() => {
                fetchReports();
                closeReportModal();
            }, 2000);
        } else {
            showStatus('❌ ' + (data.reason || 'Denúncia rejeitada'), 'error');
            console.log('❌ Denúncia rejeitada:', data.reason);
        }
    } catch (error) {
        showStatus('❌ Erro: ' + error.message, 'error');
        console.error('❌ Erro ao enviar denúncia:', error);
    } finally {
        btn.disabled = false;
        btn.innerHTML = 'Enviar';
    }
}

function showStatus(message, type) {
    const container = document.getElementById('status-message');
    const text = document.getElementById('status-text');
    
    text.textContent = message;
    text.className = `text-sm text-center ${
        type === 'success' ? 'text-green-600' :
        type === 'error' ? 'text-red-600' :
        'text-blue-600'
    }`;
    
    container.classList.remove('hidden');
}

// ========== UTILS ==========

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
    });
}

console.log('✨ GreenScan carregado com sucesso!');
