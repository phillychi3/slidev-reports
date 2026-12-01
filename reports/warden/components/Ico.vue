<script setup>
import { ICONS } from './icons.js'
defineProps({ name: String, size: { type: Number, default: 22 }, color: { type: String, default: 'currentColor' }, sw: { type: Number, default: 1.8 } })
</script>

<template>
  <svg :width="size" :height="size" viewBox="-12 -12 24 24" fill="none" :stroke="color" :stroke-width="sw" stroke-linecap="round" stroke-linejoin="round" style="display:inline-block;vertical-align:middle;flex:none">
    <path :d="ICONS[name]" />
  </svg>
</template>
