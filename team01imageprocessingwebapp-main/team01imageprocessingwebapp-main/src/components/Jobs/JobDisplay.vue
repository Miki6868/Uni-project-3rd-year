<template>
  <div class="container">
    <h1 class="title">Inspection Jobs</h1>

    <div class="input-group">
      <input
        type="text"
        class="form-control"
        placeholder="Job name..."
        v-model="userInput"
        @keyup.enter="addItem"
      />
      <button class="btn btn-success" @click="addItem">Add</button>
    </div>
    <div class="todo-table">
      <div class="table-header">
        <div class="table-cell">Job</div>
        <div class="table-cell">Actions</div>
      </div>
      <div class="table-body">
        <div
          class="table-row"
          v-for="(item, index) in filteredList"
          :key="index"
          :class="{ 'even-row': index % 2 === 0, completed: item.completed }"
        >
          <div class="table-cell" :class="{ 'completed-cell': item.completed }">
            {{ item.value }}
          </div>
          <div class="table-cell">
            <!-- <button class="btn btn-primary"
              @click="toggleCompleted(index)">
                {{ item.completed ? 'Undo' : 'Complete' }}
              </button> -->
            <button class="btn btn-primary" @click="selectJob(index)">Select</button>

            <button class="btn btn-info" @click="editItem(index)">Edit</button>
            <button class="btn btn-danger" @click="deleteItem(index)">Delete</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script setup>
import { computed, ref } from 'vue'
import { useJobStore } from '../../stores/jobStore'
import { useRouter } from 'vue-router'
import axios from 'axios';

const router = useRouter()

const userInput = ref('')
const searchInput = ref('')
// const list=ref([])

const jobStore = useJobStore()

const filteredList = computed(() => {
  return jobStore.jobList.filter((item) =>
    item.value.toLowerCase().includes(searchInput.value.toLowerCase())
  )
})

const addItem = () => {
  if (userInput.value.trim() !== '') {
    const newItem = {
      id: Math.random(),
      value: userInput.value.trim(),
      completed: false
    }
    jobStore.jobList.push(newItem)
    userInput.value = ''
  }
}
const deleteItem = (index) => {
  jobStore.jobList.splice(index, 1)
}
const editItem = (index) => {
  const editedTodo = prompt('Edit the todo:')
  if (editedTodo !== null && editedTodo.trim() !== '') {
    jobStore.jobList[index].value = editedTodo.trim()
  }
}
const selectJob = (index) => {
  jobStore.currentJob = jobStore.jobList[index].value
  router.push({ name: 'Job' })
  // console.log(list.value[index].value)
}
</script>
<style scoped>
.container {
  margin: 20px auto;
  width: 800px;
}

.title {
  text-align: center;
  font-size: 36px;
  font-weight: bold;
}

hr {
  border: 1px solid #ccc;
}

.input-group {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.form-control {
  flex: 1;
  padding: 10px;
  border-radius: 5px;
  border: 1px solid #ccc;
  margin-right: 10px;
}

.btn-success {
  border-radius: 5px;
  padding: 10px 20px;
  background-color: #28a745;
  color: white;
  border: none;
  cursor: pointer;
}

.todo-table {
  border: 1px solid #ccc;
  border-radius: 5px;
  overflow: hidden;
}

.table-header {
  display: flex;
  background-color: #f0f0f0;
  padding: 10px;
}

.table-cell {
  flex: 1;
  padding: 10px;
  font-size: 18px;
}

.table-body {
  display: grid;
}

.table-row {
  display: flex;
  border-top: 1px solid #ccc;
}

.even-row {
  background-color: #f9f9f9;
}

.completed {
  text-decoration: line-through;
}

.completed-cell {
  color: #888;
}

.btn {
  padding: 10px 20px;
  border-radius: 5px;
  cursor: pointer;
}

.btn-primary {
  background-color: #007bff;
  color: white;
  border: none;
}

.btn-info {
  background-color: #17a2b8;
  color: white;
  border: none;
}

.btn-danger {
  background-color: #dc3545;
  color: white;
  border: none;
}
button {
  margin-left: 3px;
}
</style>
