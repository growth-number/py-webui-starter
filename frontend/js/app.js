const inputEl = document.getElementById('jsonInput');
const outputEl = document.getElementById('jsonOutput');
const statusEl = document.getElementById('status');

function setStatus(msg, type) {
    statusEl.textContent = msg;
    statusEl.className = 'status ' + (type || '');
    if (type) setTimeout(function() { statusEl.textContent = ''; statusEl.className = 'status'; }, 3000);
}

async function formatJSON() {
    const raw = inputEl.value.trim();
    if (!raw) return setStatus('请输入JSON内容', 'error');
    try {
        const res = await API.formatJSON(raw);
        if (res.success) { outputEl.value = res.result; setStatus('✅ 格式化成功', 'success'); }
        else { setStatus('❌ ' + res.error, 'error'); }
    } catch (e) { setStatus('❌ 后端连接失败', 'error'); }
}

async function minifyJSON() {
    const raw = inputEl.value.trim();
    if (!raw) return setStatus('请输入JSON内容', 'error');
    try {
        const res = await API.minifyJSON(raw);
        if (res.success) { outputEl.value = res.result; setStatus('✅ 压缩成功', 'success'); }
        else { setStatus('❌ ' + res.error, 'error'); }
    } catch (e) { setStatus('❌ 后端连接失败', 'error'); }
}

function clearAll() { inputEl.value = ''; outputEl.value = ''; statusEl.textContent = ''; }

window.addEventListener('DOMContentLoaded', async function() {
    try { const res = await API.health(); console.log('Backend:', res); }
    catch (e) { setStatus('⚠️ 后端连接中...', ''); }
});
