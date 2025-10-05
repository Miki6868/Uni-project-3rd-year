import { defineStore } from 'pinia'

export const useJobStore = defineStore('jobStore', {
  state: () => ({
    currentJob: '',
    jobList: []
  }),
  actions: {},
  getters: {
    // currentModuleDetails(moduleCode) {
    //   const moduleList = this.moduleList
    //   //const moduleCode = userStore.tempModuleCode
    //   const filtered = moduleList.filter(
    //     (item) => item.module.toUpperCase() === moduleCode.toUpperCase()
    //   )
    //   //there should only be one index returned here
    //   return filtered[0]
    // },
  }

  //persist: true
})
