import { defineStore } from 'pinia'
import { getCities, getSpots } from '../api'

export const useSpotStore = defineStore('spot', {
  state: () => ({
    cities: [],
    spots: [],
    loaded: false,
  }),
  actions: {
    async loadCities() {
      if (!this.cities.length) {
        this.cities = await getCities()
      }
      return this.cities
    },
    async loadSpots(city) {
      this.spots = await getSpots(city)
      this.loaded = true
      return this.spots
    },
  },
})
