<template>
  <form @submit.prevent="handleSubmit" class="form-student-signup">
    <div class="submit-student-form">
      <button type="submit" class="btn-submit">Login</button>
    </div>
  </form>
</template>
<script setup>
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const handleSubmit = () => {
  router.push({ name: 'JobDisplay' })
}
</script>
